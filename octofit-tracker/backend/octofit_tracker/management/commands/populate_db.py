
from django.core.management.base import BaseCommand
from octofit_tracker.models import Team, User, Activity, Leaderboard, Workout

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Delete all data
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()

        # Create teams
        marvel = Team.objects.create(name='Marvel')
        dc = Team.objects.create(name='DC')

        # Create users
        tony = User.objects.create_user(username='tony', email='tony@stark.com', password='ironman', team_name=marvel.name)
        steve = User.objects.create_user(username='steve', email='steve@rogers.com', password='captain', team_name=marvel.name)
        bruce = User.objects.create_user(username='bruce', email='bruce@banner.com', password='hulk', team_name=marvel.name)
        clark = User.objects.create_user(username='clark', email='clark@kent.com', password='superman', team_name=dc.name)
        brucew = User.objects.create_user(username='brucew', email='bruce@wayne.com', password='batman', team_name=dc.name)
        diana = User.objects.create_user(username='diana', email='diana@prince.com', password='wonderwoman', team_name=dc.name)

        # Create activities
        Activity.objects.create(user=tony.username, type='run', duration=30, distance=5)
        Activity.objects.create(user=steve.username, type='cycle', duration=60, distance=20)
        Activity.objects.create(user=clark.username, type='swim', duration=45, distance=2)

        # Create workouts
        Workout.objects.create(name='Morning Cardio', description='30 min run + 20 min cycle')
        Workout.objects.create(name='Strength', description='Pushups, Pullups, Squats')

        # Create leaderboard
        Leaderboard.objects.create(user=tony.username, points=100)
        Leaderboard.objects.create(user=clark.username, points=120)
        Leaderboard.objects.create(user=steve.username, points=90)

        self.stdout.write(self.style.SUCCESS('Test data populated successfully.'))
