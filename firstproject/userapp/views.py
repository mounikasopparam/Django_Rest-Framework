
from userapp.models import User
from userapp.serializers import UserSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view


# GET
@api_view(["GET"])
def fetchdata(request):
    a = User.objects.all()
    serializer = UserSerializer(a, many=True)
    return Response(serializer.data)


# POST
@api_view(["POST"])
def savedata(request):
    serializers = UserSerializer(data=request.data)

    if serializers.is_valid():
        serializers.save()
        return Response(serializers.data)
    else:
        return Response(serializers.errors)


# PATCH
@api_view(["PATCH"])
def partialupdate(request, id):
    try:
        user = User.objects.get(id=id)
    except User.DoesNotExist:
        return Response({"message": "User not found"})

    serializers = UserSerializer(
        user, data=request.data, partial=True
    )

    if serializers.is_valid():
        serializers.save()
        return Response(serializers.data)
    else:
        return Response(serializers.errors)


# PUT
@api_view(["PUT"])
def updateUser(request, id):
    try:
        user = User.objects.get(id=id)
    except User.DoesNotExist:
        return Response({"message": "User not found"})

    serializers = UserSerializer(user, data=request.data)

    if serializers.is_valid():
        serializers.save()
        return Response(serializers.data)
    else:
        return Response(serializers.errors)


# DELETE
@api_view(["DELETE"])
def deleteUse(request, id):
    try:
        user = User.objects.get(id=id)
    except User.DoesNotExist:
        return Response({"message": "User not found"})

    user.delete()
    return Response({"message": "User deleted successfully"})
