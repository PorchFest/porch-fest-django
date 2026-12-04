from django.views.generic   import ListView
from .models                import Performer

class PerformerListView(ListView):
    template_name = 'pages/performer-signup-page/performer-list.html'
    context_object_name = 'performers'

    def get_queryset(self):
        q = self.request.GET.get("name", "").strip()

        if not q:
            return Performer.objects.none()

        return Performer.objects.filter(name__icontains=q)