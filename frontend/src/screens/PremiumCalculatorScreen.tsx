import React, { useState } from 'react';
import { Text, TextInput, TouchableOpacity, View } from 'react-native';
import { calculatePremium } from '../api/insuranceApi';

export default function PremiumCalculatorScreen() {
  const [coverage, setCoverage] = useState('500000');
  const [term, setTerm] = useState('20');
  const [age, setAge] = useState('32');
  const [result, setResult] = useState<any>(null);

  const runCalculation = async () => {
    const data = await calculatePremium({
      coverage_amount: Number(coverage),
      policy_term: Number(term),
      user_age: Number(age),
    });
    setResult(data);
  };

  return (
    <View style={{ padding: 16 }}>
      <Text style={{ fontSize: 22, fontWeight: '700', marginBottom: 12 }}>Premium Calculator</Text>
      <TextInput value={coverage} onChangeText={setCoverage} keyboardType="numeric" placeholder="Coverage amount" style={{ borderWidth: 1, borderColor: '#ccc', padding: 10, borderRadius: 8, marginBottom: 10 }} />
      <TextInput value={term} onChangeText={setTerm} keyboardType="numeric" placeholder="Policy term" style={{ borderWidth: 1, borderColor: '#ccc', padding: 10, borderRadius: 8, marginBottom: 10 }} />
      <TextInput value={age} onChangeText={setAge} keyboardType="numeric" placeholder="Age" style={{ borderWidth: 1, borderColor: '#ccc', padding: 10, borderRadius: 8, marginBottom: 10 }} />
      <TouchableOpacity onPress={runCalculation} style={{ backgroundColor: '#34C759', padding: 10, borderRadius: 8 }}>
        <Text style={{ color: '#fff', textAlign: 'center' }}>Calculate</Text>
      </TouchableOpacity>

      {result && (
        <View style={{ marginTop: 16 }}>
          <Text>Monthly Premium: {result.monthly_premium}</Text>
          <Text>Annual Premium: {result.annual_premium}</Text>
          <Text>Maturity Benefit: {result.estimated_maturity_benefit}</Text>
        </View>
      )}
    </View>
  );
}
