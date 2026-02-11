from rest_framework import serializers
from .models import Symbol, Candlestick

class SymbolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Symbol
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')

class CandlestickSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candlestick
        fields = ['timestamp', 'open', 'high', 'low', 'close', 'volume']

