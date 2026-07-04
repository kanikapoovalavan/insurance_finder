import React, { useEffect, useState } from 'react';
import { FlatList, Text, View } from 'react-native';
import { fetchRecommendations } from '../api/insuranceApi';
import { Recommendation } from '../types';

export default function HomeScreen() {
  const [items, setItems] = useState<Recommendation[]>([]);

  useEffect(() => {
    fetchRecommendations(1).then(setItems).catch(() => setItems([]));
  }, []);

  return (
    <View style={{ padding: 16 }}>
      <Text style={{ fontSize: 22, fontWeight: '700', marginBottom: 12 }}>Recommended Policies</Text>
      <FlatList
        data={items}
        keyExtractor={(item) => String(item.policy_id)}
        renderItem={({ item }) => (
          <View style={{ backgroundColor: '#f2f2f2', padding: 12, marginBottom: 10, borderRadius: 10 }}>
            <Text style={{ fontWeight: '700' }}>{item.policy_name}</Text>
            <Text>Score: {item.score}</Text>
            <Text>{item.reason}</Text>
          </View>
        )}
      />
    </View>
  );
}
