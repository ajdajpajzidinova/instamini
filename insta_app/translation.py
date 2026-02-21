from modeltranslation.translator import register, TranslationOptions
from .models import Post, Hashtag

@register(Post)
class PostTranslationOptions(TranslationOptions):
    fields = ('description',)

@register(Hashtag)
class HashtagTranslationOptions(TranslationOptions):
    fields = ('hashtag_name',)