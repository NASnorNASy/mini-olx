from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from .models import Category, Ad
from .forms import CategoryForm, AdForm
from django.views.generic import DetailView, UpdateView, DeleteView


class CategoryDetailView(DetailView):
    model = Category
    template_name = "detail_category.html"
    context_object_name = "category"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        category = self.object

        ads = category.ads.all()

        search_data = self.request.GET.get("search", "")

        if search_data:
            ads = ads.filter(title__icontains=search_data)

        context["search_data"] = search_data

        sort_by = self.request.GET.get("sort")
        if sort_by == "price":
            ads = ads.order_by("price")
        elif sort_by == "-date_created":
            ads = ads.order_by("-date_created")
        context["sort"] = sort_by

        context["ads"] = ads

        return context


class CategoryUpdateView(UpdateView):
    model = Category
    template_name = "add_category.html"
    form_class = CategoryForm


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = "delete_category.html"
    success_url = reverse_lazy("home")


class AdDetailView(DetailView):
    model = Ad
    template_name = "detail_ad.html"
    context_object_name = "ad"


class AdUpdateView(UpdateView):
    model = Ad
    template_name = "add_ad.html"
    form_class = AdForm


class AdDeleteView(DeleteView):
    model = Ad
    template_name = "delete_ad.html"
    success_url = reverse_lazy("home")


def index(request):
    categories = Category.objects.all()
    ads = Ad.objects.all()

    random_ads = Ad.objects.order_by("?")[:3]

    filter_category = request.GET.get("filter_category", "").strip().lower()
    if filter_category:
        categories = categories.filter(name__icontains=filter_category)

    return render(
        request,
        "index.html",
        {
            "categories": categories,
            "ads": ads,
            "filter_category": filter_category,
            "random_ads": random_ads,
        },
    )


def add_category(request):
    error = ""
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
        else:
            error = form.errors
    else:
        form = CategoryForm()
    return render(request, "add_category.html", {"form": form, "error": error})


def add_ad(request):
    error = ""
    if request.method == "POST":
        form = AdForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
        else:
            error = form.error
    else:
        form = AdForm()
    return render(request, "add_ad.html", {"form": form, "error": error})
