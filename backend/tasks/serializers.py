from rest_framework import serializers

class TaskInputSerializer(serializers.Serializer):
    id = serializers.CharField()
    title = serializers.CharField()
    due_date = serializers.DateField(required=False, allow_null=True)
    estimated_hours = serializers.FloatField(required=False)
    importance = serializers.IntegerField(required=False)
    dependencies = serializers.ListField(
        child=serializers.CharField(),
        required=False
    )

class AnalyzeRequestSerializer(serializers.Serializer):
    tasks = TaskInputSerializer(many=True)
    weights = serializers.DictField(required=False)
