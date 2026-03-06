from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated  # Fixed: IsAuthenticated, not IsAuthorized
from django_filters.rest_framework import DjangoFilterBackend  # Fixed: rest_framework (with underscore)

from django.utils import timezone
from django.db.models import Count, Q

from .models import Task
from .serializers import TaskSerializer
from accounts.permissions import IsOwnerOrAdmin

class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Task CRUD operations with filtering and statistics
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'priority', 'completed']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'due_date', 'priority', 'status']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """
        Filter queryset based on user role
        """
        queryset = Task.objects.select_related('user').all()
        
        # Regular users see only their own tasks
        if self.request.user.role != 'admin':
            queryset = queryset.filter(user=self.request.user)
        
        return queryset
    
    def perform_create(self, serializer):
        """Set the user when creating a task"""
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        Get task statistics for the current user
        """
        queryset = self.get_queryset()
        
        stats = {
            'total': queryset.count(),
            'by_status': queryset.values('status').annotate(count=Count('id')),
            'by_priority': queryset.values('priority').annotate(count=Count('id')),
            'completed': queryset.filter(completed=True).count(),
            'pending': queryset.filter(completed=False).count(),
            'overdue': queryset.filter(
                completed=False,
                due_date__lt=timezone.now()
            ).count() if hasattr(Task, 'due_date') else 0,
        }
        
        return Response(stats)
    
    @action(detail=False, methods=['post'])
    def bulk_delete(self, request):
        """
        Bulk delete tasks
        
        Expected request body:
        {
            "task_ids": [1, 2, 3, 4, 5]
        }
        """
        task_ids = request.data.get('task_ids', [])
        
        if not task_ids:
            return Response(
                {'error': 'No task IDs provided'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not isinstance(task_ids, list):
            return Response(
                {'error': 'task_ids must be a list'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get queryset based on user permissions
        queryset = self.get_queryset()
        tasks_to_delete = queryset.filter(id__in=task_ids)
        
        # Check if user has permission for all tasks
        if tasks_to_delete.count() != len(task_ids):
            found_ids = set(tasks_to_delete.values_list('id', flat=True))
            requested_ids = set(task_ids)
            missing_ids = requested_ids - found_ids
            
            return Response(
                {
                    'error': 'Some tasks not found or you do not have permission',
                    'missing_ids': list(missing_ids),
                    'found_count': tasks_to_delete.count(),
                    'requested_count': len(task_ids)
                },
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Perform bulk delete
        deleted_count = tasks_to_delete.delete()[0]
        
        return Response({
            'message': f'Successfully deleted {deleted_count} tasks',
            'deleted_count': deleted_count
        })