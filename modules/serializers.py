from rest_framework import serializers 
from modules.models import Module

class ModuleSerializer(serializers.ModelSerializer):

    Model = Module 
    fields = "__all__" 
    read_only_fields = ['id','module_number','created_at','updated_at']