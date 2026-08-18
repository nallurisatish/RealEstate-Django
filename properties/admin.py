from django.contrib import admin
from .models import Property, Favorite, Inquiry ,Review, PropertyImage


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):

    list_display = (
    'name',
    'owner',
    'property_type',
    'purpose',
    'price',
    'location',
    'bedrooms',
    'bathrooms',
    'created_at',
)

    list_filter = (
        'property_type',
        'purpose',
    )

    search_fields = (
    'name',
    'location',
    'owner__username',
)


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'property',
        'created_at',
    )

    list_filter = (
        'created_at',
    )

    search_fields = (
        'user__username',
        'property__name',
    )

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'phone',
        'property',
        'user',
        'created_at',
    )

    list_filter = (
        'created_at',
    )

    search_fields = (
        'name',
        'email',
        'phone',
        'property__name',
    )

    readonly_fields = (
        'created_at',
    )    
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = (
        'property',
        'user',
        'rating',
        'created_at',
    )

    list_filter = (
        'rating',
        'created_at',
    )

    search_fields = (
        'property__name',
        'user__username',
        'comment',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )
@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):

    list_display = (
        'property',
        'uploaded_at',
    )