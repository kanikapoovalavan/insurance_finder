import React, { useState } from 'react';
import { ScrollView, Text, TextInput, View } from 'react-native';

export default function UserProfileScreen() {
  const [profile, setProfile] = useState({
    name: 'Demo User',
    age: '32',
    income: '1200000',
    riskPreference: 'medium',
    employmentStatus: 'Salaried',
    dependents: '1',
    financialGoals: 'Protection + wealth accumulation',
  });

  const field = (label: string, key: keyof typeof profile) => (
    <View style={{ marginBottom: 10 }}>
      <Text>{label}</Text>
      <TextInput
        value={profile[key]}
        onChangeText={(value) => setProfile((prev) => ({ ...prev, [key]: value }))}
        style={{ borderWidth: 1, borderColor: '#ccc', borderRadius: 8, padding: 10 }}
      />
    </View>
  );

  return (
    <ScrollView style={{ padding: 16 }}>
      <Text style={{ fontSize: 22, fontWeight: '700', marginBottom: 12 }}>User Profile</Text>
      {field('Name', 'name')}
      {field('Age', 'age')}
      {field('Annual Income', 'income')}
      {field('Risk Preference', 'riskPreference')}
      {field('Employment Status', 'employmentStatus')}
      {field('Dependents', 'dependents')}
      {field('Financial Goals', 'financialGoals')}
    </ScrollView>
  );
}
