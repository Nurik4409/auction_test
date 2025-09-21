from django.core.management.base import BaseCommand
from lots.models import Auction
from django.utils import timezone

class Command(BaseCommand):
    help = 'Закрыть аукционы, время которых истекло, и определить победителей'

    def handle(self, *args, **kwargs):
        now = timezone.now()
        auctions_to_close = Auction.objects.filter(is_active=True, end_time__lte=now)
        count = 0
        for auction in auctions_to_close:
            auction.is_active = False
            auction.save()

            highest_bid = auction.bids.order_by('-amount').first()
            if highest_bid:
                winner = highest_bid.bidder
                self.stdout.write(f"Аукцион '{auction.name}' закрыт. Победитель: {winner.phone_number} со ставкой {highest_bid.amount}")
            else:
                self.stdout.write(f"Аукцион '{auction.name}' закрыт. Победителей нет.")

            count += 1

        self.stdout.write(f"Закрыто аукционов: {count}")
