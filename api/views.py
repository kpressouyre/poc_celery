import time

from rest_framework.response import Response
from rest_framework.views import APIView


class SleepView(APIView):

    def get(self, request):
        duration = float(request.query_params.get("duration", 1))

        if duration < 0:
            return Response(
                {"error": "duration must be positive"},
                status=400,
            )

        time.sleep(duration)

        return Response(
            {
                "message": "done",
                "duration": duration,
            }
        )