import React, { useEffect, useState } from 'react';
import { FlatList, Text, TextInput, TouchableOpacity, View } from 'react-native';
import { fetchPolicies } from '../api/insuranceApi';
import { Policy } from '../types';

export default function DiscoverPoliciesScreen({ navigation }: any) {
  const [query, setQuery] = useState('');
  const [policies, setPolicies] = useState<Policy[]>([]);

  const loadPolicies = () => {
    fetchPolicies(query.trim() || undefined).then(setPolicies).catch(() => setPolicies([]));
  };

  useEffect(() => {
    loadPolicies();
  }, []);

  return (
    <View style={{ padding: 16 }}>
      <TextInput
        value={query}
        onChangeText={setQuery}
        placeholder="Search by policy or provider"
        style={{ borderWidth: 1, borderColor: '#ccc', borderRadius: 8, padding: 10, marginBottom: 10 }}
      />
      <TouchableOpacity onPress={loadPolicies} style={{ backgroundColor: '#0A84FF', padding: 10, borderRadius: 8 }}>
        <Text style={{ color: '#fff', textAlign: 'center' }}>Search</Text>
      </TouchableOpacity>

      <FlatList
        style={{ marginTop: 12 }}
        data={policies}
        keyExtractor={(item) => String(item.id)}
        renderItem={({ item }) => (
          <TouchableOpacity
            onPress={() => navigation.navigate('PolicyDetails', { policyId: item.id })}
            style={{ backgroundColor: '#f6f6f6', padding: 12, marginBottom: 10, borderRadius: 10 }}
          >
            <Text style={{ fontWeight: '700' }}>{item.name}</Text>
            <Text>{item.provider}</Text>
            <Text>Monthly: {item.monthly_premium}</Text>
          </TouchableOpacity>
        )}
      />
    </View>
  );
}
