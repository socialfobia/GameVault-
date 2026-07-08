from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Game(models.Model):

    STATUS_CHOICES = [
        ('planned', 'Planned'),
        ('playing', 'Playing'),
        ('completed', 'Completed'),
    ]

    name = models.CharField(max_length=200)
    developer = models.CharField(max_length=200)
    genre = models.CharField(max_length=100)
    release_year = models.PositiveIntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='planned'
    )

    rating = models.PositiveSmallIntegerField()
    description = models.TextField(blank=True, null=True)
    cover = models.ImageField(upload_to='covers/', blank=True, null=True)
    

    steam_url = models.URLField(blank=True, null=True)

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='games'
    )

    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('Adventure', 'Adventure'),
        ('RPG', 'RPG'),
        ('Shooter', 'Shooter'),
        ('Strategy', 'Strategy'),
        ('Simulation', 'Simulation'),
        ('Racing', 'Racing'),
        ('Sports', 'Sports'),
        ('Horror', 'Horror'),
        ('Puzzle', 'Puzzle'),
    ]

    def __str__(self):
        return self.name  
    
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return f"Profile for {self.user.username}"


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
