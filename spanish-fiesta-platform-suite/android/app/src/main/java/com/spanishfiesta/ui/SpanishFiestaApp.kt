package com.spanishfiesta.ui

import androidx.compose.material.*
import androidx.compose.runtime.*
import androidx.compose.ui.tooling.preview.Preview
import com.spanishfiesta.components.*
import com.spanishfiesta.premium.PremiumModal
import com.spanishfiesta.premium.PremiumFeatures
import com.spanishfiesta.social.*
import com.spanishfiesta.games.*
import com.spanishfiesta.ar.ARMascotOverlay
import com.spanishfiesta.accessibility.AccessibilitySettings

@Composable
fun SpanishFiestaApp() {
    var premium by remember { mutableStateOf(false) }
    AccessibilitySettings()
    EventBanner()
    LanguageToggle()
    NotificationSettings()
    MascotAvatarCustomizer()
    NavigationBar()
    when (getCurrentScreen()) {
        "home" -> {
            MascotClassroom(audioSrc = "mascot_welcome_en.mp3", text = "¡Bienvenidos!")
            DailyChallenge()
            StoryMode()
            MemeReview()
        }
        "games" -> {
            HangmanGameScene(word = "Fiesta", audioSrc = "game_tutorial_hangman.mp3")
            CustomFlashcardMaker()
            LessonPlanner()
        }
        "leaderboard" -> {
            Leaderboard()
            AchievementPanel()
        }
        "premium" -> {
            PremiumModal(onUpgrade = { premium = true })
        }
        "blog" -> {
            BlogFeed()
        }
    }
    MascotLipSyncPlayer(audioSrc = "mascot_hola_es.mp3", text = "¡Aprende español jugando!")
    ARMascotOverlay()
    MascotQnA()
    SocialShare()
    if (premium) ConfettiCelebration()
    if (premium) PremiumFeatures()
}