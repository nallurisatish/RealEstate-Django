from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

from .models import (
    Property,
    Favorite,
    Inquiry,
    Review,
    PropertyImage
)


# =========================================================
# HOME PAGE
# =========================================================

def home(request):

    properties = Property.objects.all().order_by('-created_at')

    search = request.GET.get('search')
    purpose = request.GET.get('purpose')
    property_type = request.GET.get('property_type')
    max_price = request.GET.get('max_price')

    # SEARCH
    if search:
        properties = properties.filter(
            name__icontains=search
        ) | properties.filter(
            location__icontains=search
        )

    # PURPOSE
    if purpose:
        properties = properties.filter(
            purpose=purpose
        )

    # PROPERTY TYPE
    if property_type:
        properties = properties.filter(
            property_type=property_type
        )

    # MAXIMUM PRICE
    if max_price:
        try:
            properties = properties.filter(
                price__lte=max_price
            )
        except (ValueError, TypeError):
            pass

    # FAVORITES
    favorite_ids = []

    if request.user.is_authenticated:
        favorite_ids = Favorite.objects.filter(
            user=request.user
        ).values_list(
            'property_id',
            flat=True
        )

    return render(
        request,
        'properties/home.html',
        {
            'properties': properties,
            'search': search or '',
            'selected_purpose': purpose or '',
            'selected_type': property_type or '',
            'max_price': max_price or '',
            'favorite_ids': favorite_ids,
        }
    )


# =========================================================
# PROPERTY LIST
# FILTER + SORT + PAGINATION
# =========================================================

def property_list(request):

    properties = Property.objects.all()

    # -------------------------
    # LOCATION
    # -------------------------

    location = request.GET.get('location', '').strip()

    if location:
        properties = properties.filter(
            location__icontains=location
        )

    # -------------------------
    # PROPERTY TYPE
    # -------------------------

    property_type = request.GET.get(
        'property_type',
        ''
    ).strip()

    if property_type:
        properties = properties.filter(
            property_type=property_type
        )

    # -------------------------
    # PURPOSE
    # -------------------------

    purpose = request.GET.get(
        'purpose',
        ''
    ).strip()

    if purpose:
        properties = properties.filter(
            purpose=purpose
        )

    # -------------------------
    # MINIMUM PRICE
    # -------------------------

    min_price = request.GET.get(
        'min_price',
        ''
    ).strip()

    if min_price:

        try:
            properties = properties.filter(
                price__gte=float(min_price)
            )
        except (ValueError, TypeError):
            min_price = ''

    # -------------------------
    # MAXIMUM PRICE
    # -------------------------

    max_price = request.GET.get(
        'max_price',
        ''
    ).strip()

    if max_price:

        try:
            properties = properties.filter(
                price__lte=float(max_price)
            )
        except (ValueError, TypeError):
            max_price = ''

    # -------------------------
    # BEDROOMS
    # -------------------------

    bedrooms = request.GET.get(
        'bedrooms',
        ''
    ).strip()

    if bedrooms:

        try:
            properties = properties.filter(
                bedrooms__gte=int(bedrooms)
            )
        except (ValueError, TypeError):
            bedrooms = ''

    # -------------------------
    # MINIMUM AREA
    # -------------------------

    min_area = request.GET.get(
        'min_area',
        ''
    ).strip()

    if min_area:

        try:
            properties = properties.filter(
                area__gte=float(min_area)
            )
        except (ValueError, TypeError):
            min_area = ''

    # -------------------------
    # SORTING
    # -------------------------

    sort = request.GET.get(
        'sort',
        'newest'
    )

    if sort == 'price_low':

        properties = properties.order_by(
            'price'
        )

    elif sort == 'price_high':

        properties = properties.order_by(
            '-price'
        )

    elif sort == 'area_low':

        properties = properties.order_by(
            'area'
        )

    elif sort == 'area_high':

        properties = properties.order_by(
            '-area'
        )

    else:

        sort = 'newest'

        properties = properties.order_by(
            '-created_at'
        )

    # -------------------------
    # PAGINATION
    # -------------------------

    paginator = Paginator(
        properties,
        6
    )

    page_number = request.GET.get(
        'page'
    )

    page_obj = paginator.get_page(
        page_number
    )

    # -------------------------
    # CONTEXT
    # -------------------------

    context = {

        'properties': page_obj,

        'page_obj': page_obj,

        'location': location,

        'property_type': property_type,

        'purpose': purpose,

        'min_price': min_price,

        'max_price': max_price,

        'bedrooms': bedrooms,

        'min_area': min_area,

        'sort': sort,

    }

    return render(
        request,
        'properties/property_list.html',
        context
    )


# =========================================================
# PROPERTY DETAIL
# =========================================================

def property_detail(request, id):

    property = get_object_or_404(
        Property,
        id=id
    )

    reviews = Review.objects.filter(
        property=property
    ).select_related(
        'user'
    ).order_by(
        '-created_at'
    )

    total_reviews = reviews.count()

    if total_reviews > 0:

        total_rating = sum(
            review.rating
            for review in reviews
        )

        average_rating = round(
            total_rating / total_reviews,
            1
        )

    else:

        average_rating = 0

    is_favorite = False

    user_review = None

    if request.user.is_authenticated:

        is_favorite = Favorite.objects.filter(
            user=request.user,
            property=property
        ).exists()

        user_review = Review.objects.filter(
            user=request.user,
            property=property
        ).first()

    return render(
        request,
        'properties/property_detail.html',
        {
            'property': property,

            'is_favorite': is_favorite,

            'reviews': reviews,

            'user_review': user_review,

            'average_rating': average_rating,

            'total_reviews': total_reviews,
        }
    )


# =========================================================
# ADD FAVORITE
# =========================================================

@login_required(login_url='/accounts/login/')
def add_favorite(request, id):

    property = get_object_or_404(
        Property,
        id=id
    )

    Favorite.objects.get_or_create(
        user=request.user,
        property=property
    )

    return redirect(
        'property_detail',
        id=id
    )


# =========================================================
# REMOVE FAVORITE
# =========================================================

@login_required(login_url='/accounts/login/')
def remove_favorite(request, id):

    property = get_object_or_404(
        Property,
        id=id
    )

    Favorite.objects.filter(
        user=request.user,
        property=property
    ).delete()

    return redirect(
        'property_detail',
        id=id
    )


# =========================================================
# FAVORITES PAGE
# =========================================================

@login_required(login_url='/accounts/login/')
def favorites(request):

    favorite_objects = Favorite.objects.filter(
        user=request.user
    ).select_related(
        'property'
    ).order_by(
        '-created_at'
    )

    return render(
        request,
        'properties/favorites.html',
        {
            'favorite_objects': favorite_objects
        }
    )


# =========================================================
# INQUIRY / CONTACT OWNER
# =========================================================

@login_required(login_url='/accounts/login/')
def inquiry(request, id):

    property = get_object_or_404(
        Property,
        id=id
    )

    if request.method == 'POST':

        name = request.POST.get(
            'name'
        )

        email = request.POST.get(
            'email'
        )

        phone = request.POST.get(
            'phone'
        )

        message = request.POST.get(
            'message'
        )

        Inquiry.objects.create(

            property=property,

            user=request.user,

            name=name,

            email=email,

            phone=phone,

            message=message
        )

        return render(
            request,
            'properties/inquiry_success.html',
            {
                'property': property
            }
        )

    return render(
        request,
        'properties/inquiry.html',
        {
            'property': property
        }
    )


# =========================================================
# ADD / UPDATE REVIEW
# =========================================================

@login_required(login_url='/accounts/login/')
def add_review(request, id):

    property = get_object_or_404(
        Property,
        id=id
    )

    if request.method == 'POST':

        rating = request.POST.get(
            'rating'
        )

        comment = request.POST.get(
            'comment'
        )

        try:

            rating = int(
                rating
            )

        except (TypeError, ValueError):

            rating = 0

        # -------------------------
        # VALIDATE RATING
        # -------------------------

        if rating < 1 or rating > 5:

            reviews = Review.objects.filter(
                property=property
            ).select_related(
                'user'
            )

            total_reviews = reviews.count()

            if total_reviews > 0:

                total_rating = sum(
                    review.rating
                    for review in reviews
                )

                average_rating = round(
                    total_rating / total_reviews,
                    1
                )

            else:

                average_rating = 0

            return render(
                request,
                'properties/property_detail.html',
                {
                    'property': property,

                    'is_favorite':
                        Favorite.objects.filter(
                            user=request.user,
                            property=property
                        ).exists(),

                    'reviews': reviews,

                    'user_review':
                        Review.objects.filter(
                            user=request.user,
                            property=property
                        ).first(),

                    'average_rating':
                        average_rating,

                    'total_reviews':
                        total_reviews,

                    'review_error':
                        'Please select a rating between 1 and 5.'
                }
            )

        # -------------------------
        # CREATE OR UPDATE REVIEW
        # -------------------------

        Review.objects.update_or_create(

            property=property,

            user=request.user,

            defaults={

                'rating': rating,

                'comment': comment

            }
        )

        return redirect(
            'property_detail',
            id=id
        )

    return redirect(
        'property_detail',
        id=id
    )


# =========================================================
# DELETE REVIEW
# =========================================================

@login_required(login_url='/accounts/login/')
def delete_review(request, id):

    review = get_object_or_404(
        Review,
        id=id,
        user=request.user
    )

    property_id = review.property.id

    review.delete()

    return redirect(
        'property_detail',
        id=property_id
    )


# =========================================================
# ADD PROPERTY
# =========================================================

@login_required(login_url='/accounts/login/')
def add_property(request):

    if request.method == 'POST':

        property = Property.objects.create(

            owner=request.user,

            name=request.POST.get(
                'name'
            ),

            description=request.POST.get(
                'description'
            ),

            price=request.POST.get(
                'price'
            ),

            location=request.POST.get(
                'location'
            ),

            property_type=request.POST.get(
                'property_type'
            ),

            purpose=request.POST.get(
                'purpose'
            ),

            bedrooms=request.POST.get(
                'bedrooms'
            ),

            bathrooms=request.POST.get(
                'bathrooms'
            ),

            area=request.POST.get(
                'area'
            ),

            image=request.FILES.get(
                'image'
            )
        )

        # -------------------------
        # MULTIPLE GALLERY IMAGES
        # -------------------------

        gallery_images = request.FILES.getlist(
            'gallery_images'
        )

        for image in gallery_images:

            PropertyImage.objects.create(

                property=property,

                image=image
            )

        return redirect(
            'my_properties'
        )

    return render(
        request,
        'properties/add_property.html'
    )


# =========================================================
# MY PROPERTIES
# =========================================================

@login_required(login_url='/accounts/login/')
def my_properties(request):

    properties = Property.objects.filter(
        owner=request.user
    ).order_by(
        '-created_at'
    )

    return render(
        request,
        'properties/my_properties.html',
        {
            'properties': properties
        }
    )


# =========================================================
# EDIT PROPERTY
# =========================================================

@login_required(login_url='/accounts/login/')
def edit_property(request, id):

    property = get_object_or_404(
        Property,
        id=id,
        owner=request.user
    )

    if request.method == 'POST':

        property.name = request.POST.get(
            'name'
        )

        property.description = request.POST.get(
            'description'
        )

        property.price = request.POST.get(
            'price'
        )

        property.location = request.POST.get(
            'location'
        )

        property.property_type = request.POST.get(
            'property_type'
        )

        property.purpose = request.POST.get(
            'purpose'
        )

        property.bedrooms = request.POST.get(
            'bedrooms'
        )

        property.bathrooms = request.POST.get(
            'bathrooms'
        )

        property.area = request.POST.get(
            'area'
        )

        if request.FILES.get(
            'image'
        ):

            property.image = request.FILES.get(
                'image'
            )

        property.save()

        return redirect(
            'my_properties'
        )

    return render(
        request,
        'properties/edit_property.html',
        {
            'property': property
        }
    )


# =========================================================
# DELETE PROPERTY
# =========================================================

@login_required(login_url='/accounts/login/')
def delete_property(request, id):

    property = get_object_or_404(
        Property,
        id=id,
        owner=request.user
    )

    property.delete()

    return redirect(
        'my_properties'
    )
# =========================================================
# USER PROFILE
# =========================================================

@login_required(login_url='/accounts/login/')
def profile(request):

    user = request.user

    properties = Property.objects.filter(
        owner=user
    ).order_by('-created_at')

    favorite_objects = Favorite.objects.filter(
        user=user
    ).select_related('property').order_by('-created_at')

    return render(
        request,
        'properties/profile.html',
        {
            'profile_user': user,
            'properties': properties,
            'favorite_objects': favorite_objects,
        }
    )