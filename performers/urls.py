from django.urls	import path
from . 				import views

urlpatterns = [
	path('performer-search/', views.PerformerListView.as_view(), name='performer-search')
]