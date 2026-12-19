package dev.totalgame.starter

import android.view.View
import android.view.ViewGroup
import android.widget.Button
import org.junit.Assert.*
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.Robolectric
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

private fun View.buttons(): List<Button> = when (this) {
    is Button -> listOf(this)
    is ViewGroup -> (0 until childCount).flatMap { getChildAt(it).buttons() }
    else -> emptyList()
}

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36], qualifiers = "es")
class ActivityTest {
    @Test fun playPauseAndRecreate() {
        val scenario = Robolectric.buildActivity(MainActivity::class.java).setup()
        val buttons = scenario.get().window.decorView.buttons()
        assertEquals(10, buttons.size)
        val control = buttons.last()
        assertEquals("Empezar ronda", control.text.toString())
        control.performClick()
        val lit = buttons.single { it.contentDescription == "Rombo iluminado" }
        lit.performClick()
        assertEquals("Casilla vacía", lit.contentDescription)
        scenario.recreate()
        val restored = scenario.get().window.decorView.buttons()
        assertEquals("Continuar", restored.last().text.toString())
        assertFalse(restored.first().isEnabled)
        restored.last().performClick()
        assertTrue(restored.first().isEnabled)
        scenario.pause().stop().destroy()
    }
}
