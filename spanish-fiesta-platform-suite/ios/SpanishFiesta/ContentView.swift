import SwiftUI

struct ContentView: View {
    var body: some View {
        VStack {
            Image("fiesta_logo")
                .resizable()
                .frame(width: 200, height: 200)
            Text("¡Bienvenidos a Spanish Fiesta!")
                .font(.largeTitle)
            Text("Your portal for all fiesta events.")
            Image("fiesta_banner")
                .resizable()
                .frame(height: 150)
            // TODO: Add video player for sample_video.mp4
        }
    }
}