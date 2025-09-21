from django.urls import path
from .views import AuctionListView, AuctionDetailView, BidView

urlpatterns = [
    path('auctions/', AuctionListView.as_view()),
    path('auctions/<int:pk>/', AuctionDetailView.as_view()),
    path('auctions/<int:auction_id>/bid/', BidView.as_view(), name='auctions_bid_create'),
]

