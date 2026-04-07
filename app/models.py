from django.db import models
import uuid
# Create your models here.
class Task(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    name = models.CharField(max_length=50)

class TaskDetail(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    is_active = models.BooleanField(default=False)
    amount = models.IntegerField()
    task = models.ForeignKey(Task, on_delete=models.CASCADE)


