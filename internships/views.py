from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import InternshipRequest
from .serializers import InternshipRequestSerializer


# GET list of requests & POST new request
class InternshipRequestListCreateView(generics.ListCreateAPIView):
    queryset = InternshipRequest.objects.select_related('student').prefetch_related('student__groups')
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.query_params.get('status')
        if status:  # e.g. ?status=APPROVED
            queryset = queryset.filter(status=status.upper())
        return queryset

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


# GET detail, PUT full update, PATCH partial update, DELETE item
class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InternshipRequest.objects.select_related('student').prefetch_related('student__groups')
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
