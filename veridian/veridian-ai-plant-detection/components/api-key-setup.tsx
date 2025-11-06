"use client";

import { useState } from "react";
import { Key, Eye, EyeOff } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Alert, AlertDescription } from "@/components/ui/alert";
import { GoogleGenerativeAI } from "@google/generative-ai";

interface ApiKeySetupProps {
  onApiKeySet: (apiKey: string) => void;
}

export default function ApiKeySetup({ onApiKeySet }: ApiKeySetupProps) {
  const [apiKey, setApiKey] = useState("AIzaSyCLFizylXMPkSNnkU8_dehGQEtIDRIRT4U");
  const [showKey, setShowKey] = useState(false);
  const [isValidating, setIsValidating] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!apiKey.trim()) return;

    setIsValidating(true);
    setError(null);
    
    try {
      // Validate API key by making a test request
      const genAI = new GoogleGenerativeAI(apiKey.trim());
      const model = genAI.getGenerativeModel({ model: "gemini-1.5-flash" });
      
      // Test with a simple prompt
      const result = await model.generateContent("Hello");
      const response = await result.response;
      
      // If we get here, the API key works
      onApiKeySet(apiKey.trim());
      localStorage.setItem("gemini-api-key", apiKey.trim());
    } catch (error: any) {
      console.error("API key validation failed:", error);
      if (error.message?.includes("API_KEY_INVALID") || error.message?.includes("invalid")) {
        setError("Invalid API key. Please check your Gemini API key.");
      } else if (error.message?.includes("quota") || error.message?.includes("limit")) {
        setError("API quota exceeded. Please check your Gemini API usage limits.");
      } else {
        setError("Failed to validate API key. Please try again.");
      }
    } finally {
      setIsValidating(false);
    }
  };

  return (
    <Card className="w-96 shadow-lg border-emerald-100">
      <CardHeader className="bg-emerald-600 text-white p-4 rounded-t-lg">
        <div className="flex items-center gap-2">
          <Key className="h-5 w-5" />
          <h3 className="font-semibold">Setup Gemini API</h3>
        </div>
      </CardHeader>
      
      <CardContent className="p-6">
        <Alert className="mb-4 border-blue-200 bg-blue-50">
          <AlertDescription className="text-blue-700 text-sm">
            Get your free API key from{" "}
            <a 
              href="https://makersuite.google.com/app/apikey" 
              target="_blank" 
              rel="noopener noreferrer"
              className="underline font-medium"
            >
              Google AI Studio
            </a>
          </AlertDescription>
        </Alert>

        <form onSubmit={handleSubmit} className="space-y-4">
          {error && (
            <Alert className="border-red-200 bg-red-50">
              <AlertDescription className="text-red-700">
                {error}
              </AlertDescription>
            </Alert>
          )}
          
          <div className="relative">
            <Input
              type={showKey ? "text" : "password"}
              value={apiKey}
              onChange={(e) => setApiKey(e.target.value)}
              placeholder="Enter your Gemini API key..."
              className="pr-10"
            />
            <Button
              type="button"
              variant="ghost"
              size="icon"
              className="absolute right-0 top-0 h-10 w-10"
              onClick={() => setShowKey(!showKey)}
            >
              {showKey ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
            </Button>
          </div>
          
          <Button
            type="submit"
            disabled={!apiKey.trim() || isValidating}
            className="w-full bg-emerald-600 hover:bg-emerald-700"
          >
            {isValidating ? "Validating..." : "Start Chatting"}
          </Button>
        </form>

        <p className="text-xs text-gray-500 mt-4">
          Your API key is stored locally and never sent to our servers.
        </p>
      </CardContent>
    </Card>
  );
}