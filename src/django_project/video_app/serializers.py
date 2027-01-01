from rest_framework import serializers


class SetField(serializers.ListField):
    # Outras alternativas:
    # Na view, converter para Set manualmente
    # Utilizar o SerializerMethodField
    def to_internal_value(self, data):
        return set(super().to_internal_value(data))

    def to_representation(self, value):
        return list(super().to_representation(value))


class CreateVideoWithoutMediaInputSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    description = serializers.CharField(max_length=255)

    # O UseCase espera o campo launch_year, não year_launched
    launch_year = serializers.IntegerField()
    duration = serializers.DecimalField(max_digits=10, decimal_places=2)
    opened = serializers.BooleanField()
    rating = serializers.CharField(max_length=255)

    # Esses três parâmetros não possuem o sufixo _id como na orientação do desafio,
    # pois o UseCase não espera esse sufixo
    categories = SetField(child=serializers.UUIDField(), required=False, default=set)
    cast_members = SetField(child=serializers.UUIDField(), required=False, default=set)
    genres = SetField(child=serializers.UUIDField(), required=False, default=set)


class CreateVideoWithoutMediaOutputSerializer(serializers.Serializer):
    id = serializers.UUIDField()
