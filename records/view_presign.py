import boto3, os
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

class PresignUploadView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        file_name = request.data["file_name"]
        content_type = request.data["content_type"]
        key = f"users/{request.user.id}/docs/{file_name}"
        s3 = boto3.client("s3", region_name=os.environ["AWS_REGION"])
        fields = {"Content-Type": content_type}
        conditions = [["content-length-range", 0, 20_000_000]]  # 20MB
        presigned = s3.generate_presigned_post(
            Bucket=os.environ["AWS_BUCKET"],
            Key=key, Fields=fields, Conditions=[{"Content-Type": content_type}, *conditions], ExpiresIn=3600
        )
        return Response({"key": key, "presigned": presigned})
