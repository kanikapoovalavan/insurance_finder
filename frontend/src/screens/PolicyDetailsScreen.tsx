import React, { useEffect, useState } from 'react';
import { Text, TouchableOpacity, View } from 'react-native';
import { fetchPolicyById, savePolicy } from '../api/insuranceApi';

export default function PolicyDetailsScreen({ route }: any) {
  const [policy, setPolicy] = useState<any>(null);

  useEffect(() => {
    fetchPolicyById(route.params.policyId).then(setPolicy).catch(() => setPolicy(null));
  }, [route.params.policyId]);

  if (!policy) {
    return <View style={{ padding: 16 }}><Text>Loading policy details...</Text></View>;
  }

  return (
    <View style={{ padding: 16 }}>
      <Text style={{ fontSize: 22, fontWeight: '700' }}>{policy.name}</Text>
      <Text>{policy.provider}</Text>
      <Text>Coverage: {policy.sum_assured}</Text>
      <Text>Term: {policy.policy_term} years</Text>
      <Text style={{ marginTop: 10, fontWeight: '700' }}>Benefits</Text>
      {policy.benefits.map((benefit: string, idx: number) => <Text key={idx}>• {benefit}</Text>)}
      <Text style={{ marginTop: 10, fontWeight: '700' }}>Exclusions</Text>
      {policy.exclusions.map((exclusion: string, idx: number) => <Text key={idx}>• {exclusion}</Text>)}

      <TouchableOpacity onPress={() => savePolicy(1, policy.id)} style={{ marginTop: 20, backgroundColor: '#0A84FF', padding: 12, borderRadius: 8 }}>
        <Text style={{ color: '#fff', textAlign: 'center' }}>Save Policy</Text>
      </TouchableOpacity>
    </View>
  );
}
