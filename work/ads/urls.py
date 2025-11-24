from django.urls import path
from . import views


urlpatterns = [
    path("", views.index, name="home"),
    path("add_category", views.add_category, name="add-category"),
    path("add_ad", views.add_ad, name="add-ad"),
    path(
        "category/<int:pk>", views.CategoryDetailView.as_view(), name="detail-category"
    ),
    path(
        "category/<int:pk>/update",
        views.CategoryUpdateView.as_view(),
        name="update-category",
    ),
    path(
        "category/<int:pk>/delete",
        views.CategoryDeleteView.as_view(),
        name="delete-category",
    ),
    path("ad/<int:pk>", views.AdDetailView.as_view(), name="detail-ad"),
    path("ad/<int:pk>/update", views.AdUpdateView.as_view(), name="update-ad"),
    path("ad/<int:pk>/delete", views.AdDeleteView.as_view(), name="delete-ad"),
]
