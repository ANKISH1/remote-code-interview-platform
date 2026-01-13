from django.urls import path
from django.http import JsonResponse
from .views import interview_access, run_code, submit_code, dashboard
urlpatterns = [
    path("ping/", lambda request: JsonResponse({"ok": True})),

    path("interview/<uuid:token>/", interview_access, name = "interview_access"),
    path("api/run/", run_code, name = "run_code"),
    path("api/submit/<uuid:token>/", submit_code, name = "submit_code"),
    path("dashboard/", dashboard, name = "dashboard"),
]