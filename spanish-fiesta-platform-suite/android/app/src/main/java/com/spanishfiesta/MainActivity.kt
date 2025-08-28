package com.spanishfiesta

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import com.spanishfiesta.ui.*
import com.spanishfiesta.premium.PremiumManager

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        PremiumManager.init(this)
        setContent {
            SpanishFiestaApp()
        }
    }
}