import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import HomeScreen from '../screens/HomeScreen';
import DiscoverPoliciesScreen from '../screens/DiscoverPoliciesScreen';
import PremiumCalculatorScreen from '../screens/PremiumCalculatorScreen';
import PolicyDetailsScreen from '../screens/PolicyDetailsScreen';
import UserProfileScreen from '../screens/UserProfileScreen';

const Stack = createNativeStackNavigator();

export default function AppNavigator() {
  return (
    <NavigationContainer>
      <Stack.Navigator initialRouteName="Home">
        <Stack.Screen name="Home" component={HomeScreen} />
        <Stack.Screen name="DiscoverPolicies" component={DiscoverPoliciesScreen} options={{ title: 'Discover Policies' }} />
        <Stack.Screen name="PremiumCalculator" component={PremiumCalculatorScreen} options={{ title: 'Premium Calculator' }} />
        <Stack.Screen name="PolicyDetails" component={PolicyDetailsScreen} options={{ title: 'Policy Details' }} />
        <Stack.Screen name="UserProfile" component={UserProfileScreen} options={{ title: 'User Profile' }} />
      </Stack.Navigator>
    </NavigationContainer>
  );
}
