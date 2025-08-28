import SwiftUI

@main
struct SpanishFiestaApp: App {
    @State private var premium: Bool = false
    var body: some Scene {
        WindowGroup {
            NavigationView {
                List {
                    NavigationLink("Home", destination: MascotClassroom(audioSrc: "mascot_welcome_en.mp3", text: "¡Bienvenidos a la Spanish Fiesta!"))
                    NavigationLink("Games", destination: HangmanGameScene(word: "Fiesta", audioSrc: "game_tutorial_hangman.mp3"))
                    NavigationLink("Leaderboard", destination: LeaderboardView())
                    NavigationLink("Premium", destination: PremiumModal(onUpgrade: { premium = true }))
                    NavigationLink("Blog", destination: BlogFeedView())
                }
                .navigationTitle("Spanish Fiesta")
                .toolbar {
                    MascotAvatarCustomizer()
                    LanguageToggle()
                    AccessibilitySettings()
                    NotificationSettings()
                }
                .overlay(
                    Group {
                        MascotLipSyncPlayer(audioSrc: "mascot_hola_es.mp3", text: "¡Aprende español jugando!")
                        ARMascotView()
                        MascotQnAView()
                        SocialShareView()
                        if premium { ConfettiCelebrationView() }
                        if premium { PremiumFeaturesView() }
                    }
                )
            }
        }
    }
}