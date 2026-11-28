
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings

from . import views


app_name = 'djangoapp'


urlpatterns = [

    # ======================================
    # USER AUTHENTICATION
    # ======================================

    path(
        route='login',
        view=views.login_user,
        name='login'
    ),

    path(
        route='logout',
        view=views.logout_request,
        name='logout'
    ),

    path(
        route='register',
        view=views.registration,
        name='register'
    ),


    # ======================================
    # CAR MAKES AND MODELS
    # ======================================

    path(
        route='get_cars',
        view=views.get_cars,
        name='getcars'
    ),


    # ======================================
    # DEALERSHIP ENDPOINTS
    # ======================================
    path(route='get_dealers/', view=views.get_dealerships, name='get_dealers'),


    # Get all dealerships
    path(
        route='get_dealers',
        view=views.get_dealerships,
        name='get_dealers'
    ),

    # Get dealerships by state
    path(
        route='get_dealers/<str:state>',
        view=views.get_dealerships,
        name='get_dealers_by_state'
    ),

    # Get dealership details
    path(
        route='dealer/<int:dealer_id>',
        view=views.get_dealer_details,
        name='dealer_details'
    ),


    # ======================================
    # DEALERSHIP REVIEWS
    # ======================================
          <Route path="/postreview/:id" element={<PostReview/>} />


    # Get reviews of a particular dealer
    path(
        route='reviews/dealer/<int:dealer_id>',
        view=views.get_dealer_reviews,
        name='dealer_reviews'
    ),


        path(route='add_review', view=views.add_review, name='add_review'),


] + static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)
