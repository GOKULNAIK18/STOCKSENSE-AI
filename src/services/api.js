import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000/api/stocks",
});

export const getOverview = (market, symbol) =>
  API.get(`/${market}/${symbol}`);

export const getSentiment = (market, symbol) =>
  API.get(`/${market}/${symbol}/sentiment`);

export const getRecommendation = (market, symbol) =>
  API.get(`/${market}/${symbol}/recommendation`);
