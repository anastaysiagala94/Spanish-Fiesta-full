import SwiftUI

struct PigLatinTranslator: View {
    @State private var input: String = ""
    @State private var output: String = ""
    @State private var bubbleHeadEnabled: Bool = true

    var body: some View {
        VStack {
            Text("🐷 Pigify Your Words!")
            TextField("Type in English", text: $input)
                .textFieldStyle(RoundedBorderTextFieldStyle())
                .padding()
                .onChange(of: input) { newValue in
                    output = pigify(newValue)
                }
            Text("Pig Latin: \(output)")
                .font(.title2)
                .padding()
            if bubbleHeadEnabled {
                BubbleHeadView(text: output)
            }
            Toggle("Bubble-Head Float", isOn: $bubbleHeadEnabled)
                .padding()
        }
        .padding()
    }

    func pigify(_ input: String) -> String {
        func pigifyWord(_ word: String) -> String {
            let vowels = "aeiouAEIOU"
            let punctuation = word.last?.isLetter == false ? String(word.last!) : ""
            let cleaned = word.trimmingCharacters(in: .punctuationCharacters)
            let isCapital = cleaned.first?.isUppercase ?? false
            let cluster = cleaned.prefix { !"aeiouAEIOU".contains($0) }
            let rest = cleaned.dropFirst(cluster.count)
            let pigWord: String
            if let first = cleaned.first, vowels.contains(first) {
                pigWord = cleaned + "way"
            } else {
                pigWord = rest + cluster.lowercased() + "ay"
            }
            return (isCapital ? pigWord.capitalized : pigWord) + punctuation
        }
        return input.split(separator: " ").map { pigifyWord(String($0)) }.joined(separator: " ")
    }
}

struct BubbleHeadView: View {
    let text: String
    var body: some View {
        ZStack {
            Ellipse()
                .fill(Color.purple)
                .frame(width: 220, height: 100)
                .shadow(radius: 4)
            Text(text)
                .foregroundColor(.white)
                .font(.title3)
        }
        .padding(.bottom, 4)
    }
}