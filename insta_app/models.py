from django.contrib.auth.models import AbstractUser
from django.db import models


class UserProfile(AbstractUser):
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    url_network = models.URLField(blank=True, null=True)
    is_official = models.BooleanField(default=False)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.username


class Follow(models.Model):
    following = models.ForeignKey(UserProfile,  on_delete=models.CASCADE, related_name='following_set')
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='followers_set')

    class Meta:
        unique_together = ('following', 'follower')


class Hashtag(models.Model):
    hashtag_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"#{self.hashtag_name}"


class Post(models.Model):
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE,   related_name='posts')
    music = models.FileField(upload_to='post_music/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    hashtags = models.ManyToManyField(Hashtag, blank=True)
    tagged_users = models.ManyToManyField(UserProfile, blank=True, related_name='tagged_in_posts')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Post by {self.owner.username} at {self.created_date}"

class PostContent(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='content')
    file = models.FileField(upload_to='post_content/')


class PostLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    like = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'post')

class Comment(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.username} on {self.post.id}"

class CommentLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name='likes')
    like = models.BooleanField(default=False)
    class Meta:
        unique_together = ('user', 'comment')

class Favorite(models.Model):
    user = models.OneToOneField( UserProfile, on_delete=models.CASCADE, related_name='favorite_folder')

    def __str__(self):
        return f"Favorites of {self.user.username}"

class FavoriteItem(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE, related_name='items')
    post = models.ForeignKey(Post, on_delete=models.CASCADE)


class Chat(models.Model):
    person = models.ManyToManyField(UserProfile)
    created_date = models.DateField(auto_now_add=True)


class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    text = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='messages_images/', null=True, blank=True)
    video = models.FileField(upload_to='videos/', null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
