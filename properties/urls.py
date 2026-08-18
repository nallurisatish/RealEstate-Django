from django.urls import path
from . import views


urlpatterns = [

    # =====================================================
    # HOME / PROPERTY LIST
    # =====================================================

    path(
        '',
        views.property_list,
        name='property_list'
    ),

    path(
        'home/',
        views.home,
        name='home'
    ),


    # =====================================================
    # PROPERTY DETAILS
    # =====================================================

    path(
        'property/<int:id>/',
        views.property_detail,
        name='property_detail'
    ),


    # =====================================================
    # ADD PROPERTY
    # =====================================================

    path(
        'add-property/',
        views.add_property,
        name='add_property'
    ),


    # =====================================================
    # MY PROPERTIES
    # =====================================================

    path(
        'my-properties/',
        views.my_properties,
        name='my_properties'
    ),


    # =====================================================
    # EDIT PROPERTY
    # =====================================================

    path(
        'property/<int:id>/edit/',
        views.edit_property,
        name='edit_property'
    ),


    # =====================================================
    # DELETE PROPERTY
    # =====================================================

    path(
        'property/<int:id>/delete/',
        views.delete_property,
        name='delete_property'
    ),


    # =====================================================
    # FAVORITES
    # =====================================================

    path(
        'property/<int:id>/favorite/',
        views.add_favorite,
        name='add_favorite'
    ),

    path(
        'property/<int:id>/remove-favorite/',
        views.remove_favorite,
        name='remove_favorite'
    ),

    path(
        'favorites/',
        views.favorites,
        name='favorites'
    ),


    # =====================================================
    # INQUIRY / CONTACT OWNER
    # =====================================================

    path(
        'property/<int:id>/inquiry/',
        views.inquiry,
        name='inquiry'
    ),


    # =====================================================
    # REVIEWS
    # =====================================================

    path(
        'property/<int:id>/review/',
        views.add_review,
        name='add_review'
    ),

    path(
        'review/<int:id>/delete/',
        views.delete_review,
        name='delete_review'
    ),
    path(
    'profile/',
    views.profile,
    name='profile'
),
path('', views.property_list, name='property_list'),

]