from rest_framework import serializers
from .models import Plato, Pedido


class PlatoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plato
        fields = '__all__'


class PedidoSerializer(serializers.ModelSerializer):
    platos = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Plato.objects.all()
    )

    class Meta:
        model = Pedido
        fields = '__all__'