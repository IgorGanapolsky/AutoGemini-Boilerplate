package com.autogemini

import androidx.car.app.CarContext
import androidx.car.app.Screen
import androidx.car.app.model.*
import androidx.car.app.model.Action

/**
 * The main screen of the AutoGemini app, showing a list of AI-powered automotive tools.
 */
class MainScreen(carContext: CarContext) : Screen(carContext) {
    override fun onGetTemplate(): Template {
        val row1 = Row.Builder()
            .setTitle("AI Route Summary")
            .addText("Get intelligent insights about your journey.")
            .setOnClickListener { /* TODO: Launch AI summary logic */ }
            .build()

        val row2 = Row.Builder()
            .setTitle("Smart EV Charging")
            .addText("Find the best chargers based on AI analysis.")
            .setOnClickListener { /* TODO: Launch charging search */ }
            .build()

        val listConfig = ItemList.Builder()
            .addItem(row1)
            .addItem(row2)
            .build()

        return ListTemplate.Builder()
            .setSingleList(listConfig)
            .setTitle("AutoGemini Assistant")
            .setHeaderAction(Action.APP_ICON)
            .build()
    }
}
