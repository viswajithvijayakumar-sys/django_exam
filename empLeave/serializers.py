from rest_framework import serializers
from empLeave.models import User,LeaveRequest



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["id","username","password"]
        read_only_fields=["id",]
        extra_kwargs={
            "password":{"write_only":True}
        }

class LeaveRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model=LeaveRequest
        fields="__all__"
        read_only_fields=["emp_id","start_date"]

    def validate_employee_name(self, attrs):
        if not attrs.strip():
            raise serializers.ValidationError("Username can't be empty")
        return attrs
    def validate_reason(self, attrs):
        if not attrs.strip():
            raise serializers.ValidationError("reason cant be empty")
        return attrs
    # def validate(self, attrs):
    #     if attrs["end_date"]<attrs["start_date"]:
    #         raise serializers.ValidationError("The end date should be greater than start date")
    #     return attrs
