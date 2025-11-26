from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import AnalyzeRequestSerializer
from .scoring import compute_priority_scores, detect_cycles


class AnalyzeTasksAPIView(APIView):
    

    def post(self, request):
        serializer = AnalyzeRequestSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                {"error": "Invalid input", "details": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        data = serializer.validated_data
        tasks = data["tasks"]
        weights = data.get("weights")

        # Detect circular dependencies
        cycles = detect_cycles(tasks)

        # Compute priority scores
        sorted_tasks = compute_priority_scores(tasks, weights)

        return Response({
            "ok": True,
            "warnings": cycles,
            "total_tasks": len(sorted_tasks),
            "tasks": sorted_tasks
        })
        

class SuggestTasksAPIView(APIView):
    
    def post(self, request):
        serializer = AnalyzeRequestSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                {"error": "Invalid input", "details": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        data = serializer.validated_data
        tasks = data["tasks"]
        weights = data.get("weights")

        cycles = detect_cycles(tasks)
        sorted_tasks = compute_priority_scores(tasks, weights)

        return Response({
            "ok": True,
            "warnings": cycles,
            "suggestions": sorted_tasks[:3],
            "suggestions_count": min(3, len(sorted_tasks))
        })
