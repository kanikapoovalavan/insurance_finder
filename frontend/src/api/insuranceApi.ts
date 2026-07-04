import { api } from './client';
import { Policy, Recommendation } from '../types';

export const fetchPolicies = async (query?: string): Promise<Policy[]> => {
  if (query) {
    const response = await api.get<{ items: Policy[] }>(`/policies/search`, { params: { query } });
    return response.data.items;
  }

  const response = await api.get<{ items: Policy[] }>(`/policies`);
  return response.data.items;
};

export const fetchPolicyById = async (id: number): Promise<any> => {
  const response = await api.get(`/policies/${id}`);
  return response.data;
};

export const fetchRecommendations = async (userId: number): Promise<Recommendation[]> => {
  const response = await api.post<{ items: Recommendation[] }>(`/recommend`, { user_id: userId });
  return response.data.items;
};

export const calculatePremium = async (payload: {
  coverage_amount: number;
  policy_term: number;
  user_age: number;
}) => {
  const response = await api.post('/calculate', payload);
  return response.data;
};

export const savePolicy = async (userId: number, policyId: number) => {
  const response = await api.post('/save-policy', null, {
    params: { user_id: userId, policy_id: policyId },
  });
  return response.data;
};
