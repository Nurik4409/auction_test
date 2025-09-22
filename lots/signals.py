from .models import Auction, Bid
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver


@receiver(post_save, sender=Auction)
def post_save_for_auction(sender, instance, created, **kwargs):
    if not created and not instance.is_active and instance.winner is None:
        bid = Bid.objects.filter(auction__id=instance.id).order_by('-amount').first()
        if bid is not None and bid.bidder:
            instance.winner = bid.bidder
            instance.save()
    if instance.is_active is True and instance.winner is not None:
        instance.winner = None
        instance.save()