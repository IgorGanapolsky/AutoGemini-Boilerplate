package com.autogemini

import android.content.Intent
import androidx.car.app.CarAppService
import androidx.car.app.Session
import androidx.car.app.validation.HostValidator

/**
 * Entry point for the AutoGemini Car App.
 * Handles the session lifecycle and host validation.
 */
class AutoGeminiService : CarAppService() {
    override fun createHostValidator(): HostValidator {
        return HostValidator.ALLOW_ALL_HOSTS_VALIDATOR // For development
    }

    override fun onCreateSession(): Session {
        return AutoGeminiSession()
    }
}

class AutoGeminiSession : Session() {
    override fun onCreateScreen(intent: Intent): androidx.car.app.Screen {
        return MainScreen(carContext)
    }
}
