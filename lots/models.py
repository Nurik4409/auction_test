from django.db import models
from django.conf import settings
from django.utils import timezone

class Auction(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    start_price = models.DecimalField(max_digits=12, decimal_places=2)
    end_time = models.DateTimeField()
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    winner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name='won_auctions'
    )
    winning_bid = models.DecimalField(
        max_digits=12, decimal_places=2,
        null=True, blank=True
    )

    def __str__(self):
        return self.name

    def check_ended(self):
        if self.is_active and self.end_time <= timezone.now():
            self.is_active = False
            top_bid = self.bids.order_by('-amount').first()
            if top_bid:
                self.winner = top_bid.bidder
                self.winning_bid = top_bid.amount
            self.save()

class Bid(models.Model):
    auction = models.ForeignKey(Auction, related_name='bids', on_delete=models.CASCADE)
    bidder = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    bid_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bidder.phone_number} - {self.amount}"

