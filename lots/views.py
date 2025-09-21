from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils import timezone
from drf_yasg.utils import swagger_auto_schema
from .models import Auction, Bid
from .serializers import AuctionSerializer, BidReadSerializer, BidSerializer


class AuctionListView(generics.ListAPIView):
    queryset = Auction.objects.all().order_by('-end_time')
    serializer_class = AuctionSerializer
    permission_classes = [permissions.AllowAny]


class AuctionDetailView(generics.RetrieveAPIView):
    queryset = Auction.objects.all()
    serializer_class = AuctionSerializer
    permission_classes = [permissions.AllowAny]


class BidView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @swagger_auto_schema(request_body=BidSerializer)
    def post(self, request, auction_id):
        serializer = BidSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        amount = serializer.validated_data['amount']

        try:
            auction = Auction.objects.get(pk=auction_id)
        except Auction.DoesNotExist:
            return Response(data={"error": "Аукцион не найден"},
                            status=status.HTTP_404_NOT_FOUND)

        if auction.end_time <= timezone.now():
            auction.is_active = False
            auction.save()
            return Response(data={"error": "Аукцион уже завершён"},
                            status=status.HTTP_400_BAD_REQUEST)

        current_max = auction.bids.order_by('-amount').first()
        if current_max and amount <= current_max.amount:
            return Response(data={"error": "Ставка должна быть выше текущей"},
                            status=status.HTTP_400_BAD_REQUEST)

        bid = Bid.objects.create(
            auction=auction,
            bidder=request.user,
            amount=amount
        )
        return Response(BidReadSerializer(bid).data,
                        status=status.HTTP_201_CREATED)
