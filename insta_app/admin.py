from django.contrib import admin
from .models import *




@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'is_official', 'date_registered')
    search_fields = ('username', 'email')
    list_filter = ('is_official',)
    readonly_fields = ('date_registered',)




@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ('id', 'follower', 'following')
    search_fields = ('follower__username', 'following__username')
    autocomplete_fields = ('follower', 'following')




@admin.register(Hashtag)
class HashtagAdmin(admin.ModelAdmin):
    list_display = ('id', 'hashtag_name')
    search_fields = ('hashtag_name',)





class PostContentInline(admin.TabularInline):
    model = PostContent
    extra = 1


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'owner', 'created_date')
    list_filter = ('created_date',)
    search_fields = ('owner__username', 'description')
    filter_horizontal = ('hashtags', 'tagged_users')
    autocomplete_fields = ('owner',)
    inlines = [PostContentInline]




@admin.register(PostContent)
class PostContentAdmin(admin.ModelAdmin):
    list_display = ('id', 'post')
    search_fields = ('post__description',)
    autocomplete_fields = ('post',)




@admin.register(PostLike)
class PostLikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'post', 'like')
    list_filter = ('like',)
    search_fields = ('user__username', 'post__description')
    autocomplete_fields = ('user', 'post')




@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'post', 'created_date')
    search_fields = ('user__username', 'text')
    autocomplete_fields = ('user', 'post')


@admin.register(CommentLike)
class CommentLikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'comment', 'like')
    search_fields = ('user__username', 'comment__text')
    autocomplete_fields = ('user', 'comment')




@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('id', 'user')
    search_fields = ('user__username',)
    autocomplete_fields = ('user',)


@admin.register(FavoriteItem)
class FavoriteItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'favorite', 'post')
    autocomplete_fields = ('favorite', 'post')
