from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import EmployeeProfileSerializer


class MeView(APIView):
    """Returns who the caller is and which products they may access.

    The frontend calls this once right after picking up the token from
    the IdP redirect, and uses the result to decide which product
    workspaces to show in the navigation — there is no separate
    "login" concept beyond having a valid token.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile = request.user.employee_profile
        return Response(EmployeeProfileSerializer(profile).data)
