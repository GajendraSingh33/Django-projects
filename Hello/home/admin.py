from django.contrib import admin
from home.models import contact #added by gajju

# Register your models here.
admin.site.register(contact) # Registering the contactus model to make it accessible via the admin interface (added by gajju)