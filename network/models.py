from django.contrib.auth.models import AbstractUser
from django.db import models

# Import datetime module
import datetime                 

class User(AbstractUser):
    pass

# Define Post model
class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.CharField(max_length=160, default=None)
    postdate = models.DateTimeField(default=datetime.datetime.now)

    # Define __str__ method
    def __str__(self):
        # Return string representation of Post object
        return f"{self.user} to {self.text}"

# Define Follow model
class Follow(models.Model):
    follower = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='follower', default=None)
    following = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='following', default=None)
    
    # Define Meta class
    class Meta: 
        # Define unique_together field
        unique_together = (('follower', 'following'),)
    
    def __str__(self):
        # Return string representation of Follow object
        return f"{self.follower} : {self.following}"

# Define Like model
class Like(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, default=None)
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=None)

    # Define Meta class
    class Meta:
        # Define unique_together field
        unique_together = (('post', 'user'),)

    # Define __str__ method
    def __str__(self):
        # Return string representation of Like object
        return f"{self.post} : {self.user}"
