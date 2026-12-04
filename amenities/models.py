from django.db 						import models
from django.contrib.gis.db			import models as gis_models

class Amenity(models.Model):
    after_party             = models.BooleanField(default=False)
    parking                 = models.BooleanField(default=False)
    info_booth              = models.BooleanField(default=False)
    porta_potty             = models.BooleanField(default=False)
    sponsored               = models.BooleanField(default=False)
    drinking_water          = models.BooleanField(default=False)
    bicycle_repair          = models.BooleanField(default=False)
    description 		    = models.TextField(blank=True)
    picture		            = models.ImageField(upload_to='porches/', blank=True, null=True)
    other_info 		        = models.TextField(blank=True)
    coordinates 		    = gis_models.PointField(blank=True, null=True, geography=True)
    # childrens_activities    = models.BooleanField(default=False)
    # vendor                  = models.BooleanField(default=False)
    # street_address          = models.CharField(max_length=255)
    # city                    = models.CharField(blank=True, max_length=100)
    # state                   = models.CharField(blank=True, max_length=100)
    # zip_code                = models.CharField(blank=True, max_length=20)
    # country                 = models.CharField(blank=True, max_length=100)
    # created_at              = models.DateTimeField(auto_now_add=True)
    # original_created_at     = models.DateTimeField(null=True, blank=True)
    # slug                    = models.SlugField(unique=True, blank=True, max_length=255)
    # number                  = models.SmallIntegerField(null=True, blank=True)

    # def __str__(self):
    #     return self.name