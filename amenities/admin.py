from django.contrib 		    import admin
from django.contrib.gis.db 	    import models
from mapwidgets.widgets 	    import GoogleMapPointFieldWidget
from .models                    import Amenity

@admin.register(Amenity)
class AmenityAdmin(admin.ModelAdmin):
    formfield_overrides		= {
        models.PointField: {"widget": GoogleMapPointFieldWidget},
    }