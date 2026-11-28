import logging
import json

from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.csrf import csrf_exempt

from .models import CarMake, CarModel
from .populate import initiate
from .restapis import get_request, analyze_review_sentiments, post_review


# Get an instance of a logger
logger = logging.getLogger(__name__)


# ==========================================
# USER LOGIN
# ==========================================

@csrf_exempt
def login_user(request):

    data = json.loads(request.body)

    username = data['userName']
    password = data['password']

    user = authenticate(
        username=username,
        password=password
    )

    data = {"userName": username}

    if user is not None:
        login(request, user)

        data = {
            "userName": username,
            "status": "Authenticated"
        }

    return JsonResponse(data)


# ==========================================
# USER LOGOUT
# ==========================================

def logout_request(request):

    logout(request)

    return JsonResponse({
        "userName": ""
    })


# ==========================================
# USER REGISTRATION
# ==========================================

@csrf_exempt
def registration(request):

    data = json.loads(request.body)

    username = data['userName']
    password = data['password']
    first_name = data['firstName']
    last_name = data['lastName']
    email = data['email']

    # Check if username already exists
    if User.objects.filter(username=username).exists():

        return JsonResponse({
            "userName": username,
            "error": "Already Registered"
        })

    # Create a new user
    user = User.objects.create_user(
        username=username,
        first_name=first_name,
        last_name=last_name,
        password=password,
        email=email
    )

    # Automatically log in the registered user
    login(request, user)

    logger.debug("%s is a new user", username)

    return JsonResponse({
        "userName": username,
        "status": "Authenticated"
    })


# ==========================================
# GET ALL DEALERS OR FILTER BY STATE
# ==========================================

def get_dealerships(request, state="All"):

    if state == "All":
        endpoint = "/fetchDealers"
    else:
        endpoint = "/fetchDealers/" + state

    dealerships = get_request(endpoint)

    if dealerships is None:
        return JsonResponse({
            "status": 502,
            "message": "Unable to retrieve dealerships"
        }, status=502)

    return JsonResponse({
        "status": 200,
        "dealers": dealerships
    })


# ==========================================
# GET DEALER DETAILS BY ID
# ==========================================

def get_dealer_details(request, dealer_id):

    if not dealer_id:
        return JsonResponse({
            "status": 400,
            "message": "Bad Request"
        }, status=400)

    endpoint = "/fetchDealer/" + str(dealer_id)

    dealership = get_request(endpoint)

    if dealership is None:
        return JsonResponse({
            "status": 502,
            "message": "Unable to retrieve dealership"
        }, status=502)

    return JsonResponse({
        "status": 200,
        "dealer": dealership
    })


# ==========================================
# GET DEALER REVIEWS WITH SENTIMENT ANALYSIS
# ==========================================

def get_dealer_reviews(request, dealer_id):

    if not dealer_id:
        return JsonResponse({
            "status": 400,
            "message": "Bad Request"
        }, status=400)

    endpoint = "/fetchReviews/dealer/" + str(dealer_id)

    reviews = get_request(endpoint)

    if reviews is None:
        return JsonResponse({
            "status": 502,
            "message": "Unable to retrieve reviews"
        }, status=502)

    # Analyze the sentiment of each review
    for review_detail in reviews:

        response = analyze_review_sentiments(
            review_detail["review"]
        )

        if response and "sentiment" in response:
            review_detail["sentiment"] = response["sentiment"]
        else:
            review_detail["sentiment"] = "neutral"

    return JsonResponse({
        "status": 200,
        "reviews": reviews
    })


# ==========================================
# GET ALL CAR MAKES AND MODELS
# ==========================================

def get_cars(request):

    count = CarMake.objects.count()

    # Populate the database if it is empty
    if count == 0:
        initiate()

    car_models = CarModel.objects.select_related('car_make')

    cars = []

    for car_model in car_models:

        cars.append({
            "CarModel": car_model.name,
            "CarMake": car_model.car_make.name
        })

    return JsonResponse({
        "CarModels": cars
    })


# ==========================================
# ADD REVIEW
# ==========================================

@csrf_exempt
def add_review(request):

    if request.user.is_anonymous:
        return JsonResponse({
            "status": 403,
            "message": "Unauthorized"
        })

    data = json.loads(request.body)

    try:
        post_review(data)
        return JsonResponse({"status": 200})
    except Exception as err:
        logger.error("Error in posting review: %s", err)
        return JsonResponse({
            "status": 401,
            "message": "Error in posting review"
        })
