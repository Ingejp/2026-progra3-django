from django.db import models


class Curso(models.Model):
    codigo      = models.CharField(max_length=20, unique=True)
    nombre      = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    creditos    = models.PositiveSmallIntegerField()
    is_active   = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

    class Meta:
        db_table = 'curso'
        ordering = ['codigo']
