import Vision
for path in CommandLine.arguments.dropFirst(){
 let req = VNRecognizeTextRequest()
 req.usesCPUOnly = true
 try VNImageRequestHandler(url: URL(fileURLWithPath:path)).perform([req])
 print((req.results ?? []).compactMap{$0.topCandidates(1).first?.string}.joined(separator:" ").replacingOccurrences(of:"\n",with:" "))
}
