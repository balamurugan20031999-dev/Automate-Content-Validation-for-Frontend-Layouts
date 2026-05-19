from rest_framework.views import APIView
from rest_framework.response import Response
from content.models import Content
from content.serializers import ContentSerializer
from layout_service.service import build_all_layouts

class LayoutContentAPIView(APIView):
    def get(self, request):
        contents = Content.objects.all()
        layout_dict = build_all_layouts(contents)

        # Serialize items for each layout
        for layout, data in layout_dict.items():
            serializer = ContentSerializer(data["items"], many=True)
            layout_dict[layout]["items"] = serializer.data

        return Response(layout_dict)
