from rest_framework import serializers
from .models import Auction, Bid


class BidReadSerializer(serializers.ModelSerializer):
    bidder = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Bid
        fields = ['id', 'bidder', 'amount', 'bid_time']


class AuctionSerializer(serializers.ModelSerializer):
    bids = BidReadSerializer(many=True, read_only=True)
    owner = serializers.StringRelatedField(read_only=True)
    winner = serializers.SerializerMethodField()
    class Meta:
        model = Auction
        fields = [
            'id', 'name', 'description', 'start_price', 'end_time',
            'owner', 'is_active', 'bids', 'winner'
        ]

    def get_winner(self, obj):
        if hasattr(obj, 'winner') and obj.winner:
            return {
                "name": str(obj.winner),
                "phone_number": getattr(obj.winner, "phone_number", None)
            }
        return None



class BidSerializer(serializers.Serializer):
    amount = serializers.DecimalField(max_digits=10, decimal_places=2)
