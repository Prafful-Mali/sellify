from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from django.db.models import Sum, Case, When, BooleanField
from .models import TaskDetail


class TaskView(ViewSet):
    def list(self, request):
        queryset = TaskDetail.objects.filter(
            task_id__in=["2641318a-184d-45c9-925c-51616f953e71"]
        ).values("task").annotate(
            correct_amount=Sum("amount"),
            correct_is_active=Case(
                When(is_active=True, then=True),
                default=False,
                output_field=BooleanField(),
            )
        )

        return Response(queryset)


# ItemDetail.objects.filter(
#             item_id__in=[single_item_id]
#         ).values('item').annotate(
#             correct_amount=Sum('amount'),
#             correct_is_verified=Case(
#                 When(is_verified=True, then=True),
#                 default=False,
#                 output_field=BooleanField(),
#             )
#         )