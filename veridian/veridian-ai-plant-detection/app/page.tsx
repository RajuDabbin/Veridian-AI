"use client";

import type React from "react";

import { useState, useEffect } from "react";
import {
  Upload,
  Leaf,
  Microscope,
  Sparkles,
  ChevronRight,
  AlertCircle,
  Wifi,
  WifiOff,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Alert, AlertDescription } from "@/components/ui/alert";
import ApiKeySetup from "@/components/api-key-setup";

interface Compound {
  name: string;
  smiles: string;
  therapeutic_uses: string[];
}

interface PredictionResult {
  input_image: string;
  status: string;
  predicted_species: string;
  compounds: Compound[];
}

export default function VeridianAI() {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [isDragging, setIsDragging] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState<PredictionResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [apiStatus, setApiStatus] = useState<"unknown" | "online" | "offline">(
    "unknown"
  );


  const handleFileSelect = (file: File) => {
    if (file && file.type.startsWith("image/")) {
      setSelectedFile(file);
      setResult(null);
      setError(null);
    } else {
      setError("Please select a valid image file (JPG, PNG, GIF, etc.)");
    }
  };

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(false);
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(false);
    const files = e.dataTransfer.files;
    if (files.length > 0) {
      handleFileSelect(files[0]);
    }
  };

  const handleFileInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (files && files.length > 0) {
      handleFileSelect(files[0]);
    }
  };

  const testApiConnection = async () => {
    try {
      const response = await fetch("http://127.0.0.1:8000/api/predict/", {
        method: "POST",
        mode: "cors",
      });
      setApiStatus("online");
      return true;
    } catch (err) {
      console.error("API connection test failed:", err);
      setApiStatus("offline");
      return false;
    }
  };

  const analyzeImage = async () => {
    if (!selectedFile) return;

    setIsLoading(true);
    setError(null);

    try {
      // First test API connection
      console.log("Testing API connection...");
      const isApiOnline = await testApiConnection();

      if (!isApiOnline) {
        throw new Error(
          "Cannot connect to the API server. Please ensure the backend is running on http://127.0.0.1:8000"
        );
      }

      console.log("API is online, proceeding with image analysis...");

      // Try multiple request methods
      let response: Response | null = null;
      let lastError: Error | null = null;

      // Method 1: POST with FormData (most common for file uploads)
      try {
        console.log("Trying POST with FormData...");
        const formData = new FormData();
        formData.append("image", selectedFile);

        response = await fetch("http://127.0.0.1:8000/api/predict/", {
          method: "POST",
          mode: "cors",
          body: formData,
        });

        if (response.ok) {
          console.log("POST with FormData successful");
        }
      } catch (err) {
        console.log("POST with FormData failed:", err);
        lastError = err as Error;
      }

      // Method 2: POST with base64 encoded image (if FormData fails)
      if (!response || !response.ok) {
        try {
          console.log("Trying POST with base64...");
          const base64 = await fileToBase64(selectedFile);

          response = await fetch("localhost:8000/api/predict/", {
            method: "POST",
            mode: "cors",
            headers: {
              "Content-Type": "File",
            },
            body: JSON.stringify({
              image: selectedFile,
            }),
          });

          if (response.ok) {
            console.log("POST with base64 successful");
          }
        } catch (err) {
          console.log("POST with base64 failed:", err);
          lastError = err as Error;
        }
      }

      // Method 3: GET with query parameter (as mentioned in requirements)
      if (!response || !response.ok) {
        try {
          console.log("Trying GET with query parameter...");
          const base64 = await fileToBase64(selectedFile);
          const encodedImage = encodeURIComponent(base64);

          response = await fetch(
            `localhost:8000/api/predict/?image=${selectedFile}`,
            {
              method: "POST",
              mode: "cors",
            }
          );

          if (response.ok) {
            console.log("GET with query parameter successful");
          }
        } catch (err) {
          console.log("GET with query parameter failed:", err);
          lastError = err as Error;
        }
      }

      if (!response || !response.ok) {
        const errorMessage = response
          ? `API returned ${response.status}: ${response.statusText}`
          : `Network error: ${lastError?.message || "Unknown error"}`;
        throw new Error(errorMessage);
      }

      const data = await response.json();
      console.log("API response data:", data);

      if (data.status === "success") {
        setResult(data);
      } else {
        throw new Error(data.message || "Analysis failed");
      }
    } catch (err) {
      console.error("Error during API call:", err);
      const errorMessage =
        err instanceof Error ? err.message : "Unknown error occurred";

      if (
        errorMessage.includes("Failed to fetch") ||
        errorMessage.includes("Network error")
      ) {
        setError(
          "Cannot connect to the API server. Please check:\n" +
            "• Is the backend server running on http://127.0.0.1:8000?\n" +
            "• Are there any firewall or network restrictions?\n" +
            "• Try refreshing the page and try again."
        );
      } else {
        setError(`Analysis failed: ${errorMessage}`);
      }
    } finally {
      setIsLoading(false);
    }
  };

  const fileToBase64 = (file: File): Promise<string> => {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.readAsDataURL(file);
      reader.onload = () => {
        const result = reader.result as string;
        // Remove the data:image/jpeg;base64, prefix
        const base64 = result.split(",")[1];
        resolve(base64);
      };
      reader.onerror = (error) => reject(error);
    });
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-emerald-50 via-white to-teal-50">
      {/* Header */}
      <header className="border-b border-emerald-100 bg-white/80 backdrop-blur-sm sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="relative">
                <Leaf className="h-8 w-8 text-emerald-600" />
                <Sparkles className="h-4 w-4 text-emerald-400 absolute -top-1 -right-1 animate-pulse" />
              </div>
              <div>
                <h1 className="text-2xl font-bold bg-gradient-to-r from-emerald-600 to-teal-600 bg-clip-text text-transparent">
                  Veridian AI
                </h1>
                <p className="text-sm text-gray-600">
                  Medicinal Plant Detection
                </p>
              </div>
            </div>

            {/* API Status Indicator */}
            <div className="flex items-center gap-2">
              {apiStatus === "online" && (
                <div className="flex items-center gap-1 text-green-600">
                  <Wifi className="h-4 w-4" />
                  <span className="text-sm">API Online</span>
                </div>
              )}
              {apiStatus === "offline" && (
                <div className="flex items-center gap-1 text-red-600">
                  <WifiOff className="h-4 w-4" />
                  <span className="text-sm">API Offline</span>
                </div>
              )}
              <Button
                variant="outline"
                size="sm"
                onClick={testApiConnection}
                className="text-xs"
              >
                Test Connection
              </Button>
            </div>
          </div>
        </div>
      </header>

      <main className="container mx-auto px-4 py-8">
        {/* Hero Section */}
        <div className="text-center mb-12 animate-fade-in">
          <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
            Discover Nature's{" "}
            <span className="bg-gradient-to-r from-emerald-600 to-teal-600 bg-clip-text text-transparent">
              Medicine
            </span>
          </h2>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto mb-8">
            Upload a plant image and unlock its medicinal compounds and
            therapeutic properties using advanced AI analysis.
          </p>
        </div>

        {/* Upload Section */}
        <Card className="max-w-2xl mx-auto mb-8 shadow-lg border-emerald-100">
          <CardContent className="p-8">
            <div
              className={`border-2 border-dashed rounded-xl p-8 text-center transition-all duration-300 cursor-pointer ${
                isDragging
                  ? "border-emerald-400 bg-emerald-50"
                  : "border-gray-300 hover:border-emerald-300 hover:bg-emerald-50/50"
              }`}
              onDragOver={handleDragOver}
              onDragLeave={handleDragLeave}
              onDrop={handleDrop}
              onClick={() => document.getElementById("file-input")?.click()}
            >
              <div className="flex flex-col items-center gap-4">
                <div className="relative">
                  <Upload className="h-12 w-12 text-emerald-600" />
                  <div className="absolute inset-0 animate-ping">
                    <Upload className="h-12 w-12 text-emerald-300 opacity-75" />
                  </div>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-gray-900 mb-2">
                    Upload Plant Image
                  </h3>
                  <p className="text-gray-600 mb-4">
                    Drag and drop your image here, or click anywhere in this
                    area
                  </p>
                  <input
                    type="file"
                    accept="image/*"
                    onChange={handleFileInputChange}
                    className="hidden"
                    id="file-input"
                  />
                  <Button variant="outline" className="pointer-events-none">
                    Choose File
                  </Button>
                </div>
              </div>
            </div>

            {selectedFile && (
              <div className="mt-6 p-4 bg-emerald-50 rounded-lg border border-emerald-200">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <div className="w-12 h-12 bg-emerald-100 rounded-lg flex items-center justify-center">
                      <Leaf className="h-6 w-6 text-emerald-600" />
                    </div>
                    <div>
                      <p className="font-medium text-gray-900">
                        {selectedFile.name}
                      </p>
                      <p className="text-sm text-gray-600">
                        {(selectedFile.size / 1024 / 1024).toFixed(2)} MB
                      </p>
                    </div>
                  </div>
                  <Button
                    onClick={analyzeImage}
                    disabled={isLoading}
                    className="bg-emerald-600 hover:bg-emerald-700"
                  >
                    {isLoading ? (
                      <div className="flex items-center gap-2">
                        <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                        Analyzing...
                      </div>
                    ) : (
                      <div className="flex items-center gap-2">
                        <Microscope className="h-4 w-4" />
                        Analyze Plant
                      </div>
                    )}
                  </Button>
                </div>
              </div>
            )}

            {error && (
              <Alert className="mt-4 border-red-200 bg-red-50">
                <AlertCircle className="h-4 w-4" />
                <AlertDescription className="text-red-700 whitespace-pre-line">
                  {error}
                </AlertDescription>
              </Alert>
            )}
          </CardContent>
        </Card>

        {/* Results Section */}
        {result && (
          <div className="max-w-6xl mx-auto animate-fade-in">
            <Card className="mb-8 shadow-lg border-emerald-100">
              <CardContent className="p-8">
                <div className="text-center mb-6">
                  <Badge className="bg-emerald-100 text-emerald-800 text-lg px-4 py-2 mb-4">
                    Analysis Complete
                  </Badge>
                  <h3 className="text-3xl font-bold text-gray-900 mb-2">
                    {result.predicted_species}
                  </h3>
                  <p className="text-gray-600">
                    Identified {result.compounds.length} medicinal compounds
                  </p>
                </div>
              </CardContent>
            </Card>

            <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
              {result.compounds.map((compound, index) => (
                <Card
                  key={index}
                  className="group hover:shadow-xl transition-all duration-300 border-emerald-100 hover:border-emerald-200 animate-slide-up"
                  style={{ animationDelay: `${index * 100}ms` }}
                >
                  <CardContent className="p-6">
                    <div className="flex items-start justify-between mb-4">
                      <h4 className="text-lg font-semibold text-gray-900 group-hover:text-emerald-700 transition-colors">
                        {compound.name}
                      </h4>
                      <ChevronRight className="h-5 w-5 text-gray-400 group-hover:text-emerald-600 group-hover:translate-x-1 transition-all" />
                    </div>

                    <div className="mb-4">
                      <p className="text-sm text-gray-600 mb-2">
                        SMILES Structure:
                      </p>
                      <code className="text-xs bg-gray-100 p-2 rounded block break-all font-mono">
                        {compound.smiles}
                      </code>
                    </div>

                    <div>
                      <p className="text-sm text-gray-600 mb-3">
                        Therapeutic Uses:
                      </p>
                      <div className="flex flex-wrap gap-2">
                        {compound.therapeutic_uses.map((use, useIndex) => (
                          <Badge
                            key={useIndex}
                            variant="secondary"
                            className="bg-emerald-50 text-emerald-700 hover:bg-emerald-100 transition-colors"
                          >
                            {use}
                          </Badge>
                        ))}
                      </div>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </div>
        )}
      </main>



      {/* Footer */}
      <footer className="mt-16 border-t border-emerald-100 bg-white/80 backdrop-blur-sm">
        <div className="container mx-auto px-4 py-8 text-center">
          <p className="text-gray-600">
            Powered by AI • Advancing Natural Medicine Research
          </p>
        </div>
      </footer>
    </div>
  );
}
