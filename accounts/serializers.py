from rest_framework import serializers


class LoginSerializer(serializers.Serializer):
    """Accepts and validates login credentials from the request body."""

    username = serializers.CharField(required=True, allow_blank=False)
    password = serializers.CharField(
        required=True,
        allow_blank=False,
        write_only=True,
        style={"input_type": "password"},
    )
