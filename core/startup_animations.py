from __future__ import annotations

import math
import random
import time
from dataclasses import dataclass
from enum import Enum
from typing import Callable

from PyQt6.QtCore import (
    QEasingCurve, QObject, QPointF, QPropertyAnimation, QRectF, Qt, QTimer,
    pyqtSignal, pyqtSlot,
)
from PyQt6.QtGui import (
    QColor, QFont, QKeySequence, QLinearGradient, QPainter, QPainterPath,
    QPen, QRadialGradient, QShortcut,
)
from PyQt6.QtWidgets import QApplication, QGraphicsOpacityEffect, QPushButton, QWidget


class AnimationKind(str, Enum):
    PARTICLES = "particles"
    NEURAL_NETWORK = "neural_network"
    AI_BRAIN = "ai_brain"
    ENERGY_RINGS = "energy_rings"
    DIGITAL_GRID = "digital_grid"
    HOLOGRAPHIC_INTERFACE = "holographic_interface"
    GLOWING_LOGO = "glowing_logo"
    WAVEFORM = "waveform"
    ELECTRICITY = "electricity"
    PORTAL = "portal"
    DATA_STREAM = "data_stream"
    FLOATING_ELEMENTS = "floating_elements"
    SCANNER = "scanner"
    RADAR = "radar"
    LIGHT_SWEEP = "light_sweep"
    MORPHING_SPHERE = "morphing_sphere"
    NEURAL_NODES = "neural_nodes"
    AMBIENT_BACKGROUND = "ambient_background"
    VOICE_VISUALIZER = "voice_visualizer"
    LOADING_PROGRESS = "loading_progress"


@dataclass
class _Particle:
    x: float
    y: float
    vx: float
    vy: float
    radius: float
    phase: float


class ParticleEngine:
    def __init__(self, count: int = 88, seed: int = 41):
        self._random = random.Random(seed)
        self.particles = [
            _Particle(
                self._random.random(),
                self._random.random(),
                self._random.uniform(-0.018, 0.018),
                self._random.uniform(-0.016, 0.016),
                self._random.uniform(0.8, 2.0),
                self._random.random() * math.tau,
            )
            for _ in range(count)
        ]

    def step(self, delta: float, reduced_motion: bool = False) -> None:
        if reduced_motion:
            return
        scale = min(2.0, max(0.0, delta * 60.0))
        for particle in self.particles:
            particle.x = (particle.x + particle.vx * scale) % 1.0
            particle.y = (particle.y + particle.vy * scale) % 1.0
            particle.phase += delta * 1.2


class NeuralNetworkRenderer:
    @staticmethod
    def draw(painter: QPainter, particles: list[_Particle], width: float,
             height: float, time_value: float, opacity: float = 1.0) -> None:
        max_distance = min(width, height) * 0.145
        painter.setBrush(Qt.BrushStyle.NoBrush)
        for index, particle in enumerate(particles):
            x1, y1 = particle.x * width, particle.y * height
            for other in particles[index + 1:index + 10]:
                x2, y2 = other.x * width, other.y * height
                distance = math.hypot(x1 - x2, y1 - y2)
                if distance < max_distance:
                    alpha = int((1.0 - distance / max_distance) * 42 * opacity)
                    painter.setPen(QPen(QColor(0, 190, 255, alpha), 0.8))
                    painter.drawLine(QPointF(x1, y1), QPointF(x2, y2))


class AICoreAnimation:
    @staticmethod
    def draw(painter: QPainter, center: QPointF, radius: float,
             time_value: float, progress: float, reduced_motion: bool) -> None:
        radius *= 0.72 + 0.28 * max(0.0, min(1.0, progress))
        pulse = 1.0 if reduced_motion else 0.94 + 0.06 * math.sin(time_value * 1.4)
        radius *= pulse
        glow = QRadialGradient(center, radius * 1.65)
        glow.setColorAt(0.0, QColor(0, 185, 255, 55))
        glow.setColorAt(0.42, QColor(24, 80, 240, 20))
        glow.setColorAt(1.0, QColor(0, 5, 18, 0))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(glow)
        painter.drawEllipse(center, radius * 1.65, radius * 1.65)

        sphere = QRadialGradient(
            center + QPointF(-radius * 0.24, -radius * 0.28), radius * 1.15
        )
        sphere.setColorAt(0.0, QColor(139, 250, 255, 215))
        sphere.setColorAt(0.22, QColor(28, 168, 255, 135))
        sphere.setColorAt(0.74, QColor(6, 34, 104, 105))
        sphere.setColorAt(1.0, QColor(1, 7, 23, 5))
        painter.setBrush(sphere)
        painter.setPen(QPen(QColor(68, 221, 255, 120), 1.0))
        painter.drawEllipse(center, radius * 0.72, radius * 0.72)


class LogoRevealAnimation:
    @staticmethod
    def draw(painter: QPainter, center: QPointF, time_value: float,
             progress: float, reduced_motion: bool) -> None:
        alpha = int(255 * max(0.0, min(1.0, progress)))
        zoom = 0.94 + 0.06 * progress
        painter.save()
        painter.translate(center)
        painter.scale(zoom, zoom)
        painter.setFont(QFont("Segoe UI", 30, QFont.Weight.Light))
        gradient = QLinearGradient(-230, 0, 230, 0)
        gradient.setColorAt(0.0, QColor(37, 124, 255, alpha))
        gradient.setColorAt(0.48, QColor(188, 251, 255, alpha))
        gradient.setColorAt(1.0, QColor(76, 121, 255, alpha))
        painter.setPen(QPen(gradient, 1))
        painter.drawText(QRectF(-250, -24, 500, 52),
                         Qt.AlignmentFlag.AlignCenter, "DEVA AI OS")
        painter.setFont(QFont("Consolas", 10, QFont.Weight.DemiBold))
        painter.setPen(QColor(95, 207, 244, int(alpha * 0.78)))
        painter.drawText(QRectF(-150, 30, 300, 24),
                         Qt.AlignmentFlag.AlignCenter, "NEURAL COMMAND SYSTEM")
        if not reduced_motion:
            sweep_x = -280 + ((time_value * 180) % 560)
            painter.setPen(QPen(QColor(150, 248, 255, int(alpha * 0.72)), 1.5))
            painter.drawLine(QPointF(sweep_x, -28), QPointF(sweep_x + 18, 24))
        painter.restore()


class EnergyPortalAnimation:
    @staticmethod
    def draw(painter: QPainter, center: QPointF, start_radius: float,
             max_radius: float, time_value: float, progress: float,
             reduced_motion: bool) -> None:
        if progress <= 0:
            return
        radius = start_radius + (max_radius - start_radius) * min(1.0, progress)
        angle = 0.0 if reduced_motion else time_value * 34
        painter.save()
        painter.translate(center)
        for index, color in enumerate((
            QColor(0, 220, 255, 150),
            QColor(86, 82, 255, 135),
            QColor(88, 180, 255, 110),
        )):
            painter.save()
            painter.rotate(angle * (1 if index % 2 == 0 else -0.62) + index * 40)
            rect = QRectF(-radius * (1 + index * 0.13),
                          -radius * (1 + index * 0.13),
                          radius * 2 * (1 + index * 0.13),
                          radius * 2 * (1 + index * 0.13))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(color, 1.3 + index * 0.35))
            painter.drawArc(rect, 12 * 16, 218 * 16)
            painter.drawArc(rect, 246 * 16, 72 * 16)
            painter.restore()
        painter.restore()


class AnimationLibrary:
    def __init__(self, reduced_motion: bool = False, low_performance: bool = False):
        self.reduced_motion = reduced_motion
        self.low_performance = low_performance
        self.enabled_effects = set(AnimationKind)
        self.particles = ParticleEngine(count=48 if low_performance else 88)
        self._brain_nodes = self._make_brain_nodes()

    @staticmethod
    def _make_brain_nodes() -> list[tuple[float, float]]:
        rng = random.Random(17)
        nodes = []
        while len(nodes) < 38:
            x, y = rng.uniform(-1, 1), rng.uniform(-0.74, 0.74)
            if (x / 0.94) ** 2 + (y / 0.72) ** 2 <= 1:
                nodes.append((x, y))
        return nodes

    def set_enabled(self, kind: AnimationKind | str, enabled: bool) -> None:
        self.enabled_effects.discard(AnimationKind(kind))
        if enabled:
            self.enabled_effects.add(AnimationKind(kind))

    def render(self, painter: QPainter, width: float, height: float,
               time_value: float, phase: int, phase_progress: float,
               statuses: dict[str, tuple[str, str]], audio_level: float = 0.0) -> None:
        center = QPointF(width * 0.5, height * 0.385)
        radius = min(width, height) * 0.145
        reduced = self.reduced_motion
        phase_alpha = 0.18 + 0.82 * min(1.0, time_value / 2.2)
        core_progress = min(1.0, max(0.0, (phase - 2 + phase_progress) / 2))
        logo_progress = min(1.0, max(0.0, phase - 4 + phase_progress))

        if AnimationKind.AMBIENT_BACKGROUND in self.enabled_effects:
            self._ambient(painter, width, height, time_value)
        if AnimationKind.DIGITAL_GRID in self.enabled_effects:
            self._grid(painter, width, height, phase_alpha)
        if AnimationKind.HOLOGRAPHIC_INTERFACE in self.enabled_effects:
            self._interface(painter, width, height, time_value)
        if AnimationKind.DATA_STREAM in self.enabled_effects:
            self._data_stream(painter, width, height, time_value)
        if AnimationKind.PARTICLES in self.enabled_effects:
            self._draw_particles(painter, width, height, time_value)
        if AnimationKind.NEURAL_NETWORK in self.enabled_effects:
            NeuralNetworkRenderer.draw(
                painter, self.particles.particles, width, height, time_value
            )
        if AnimationKind.MORPHING_SPHERE in self.enabled_effects and phase >= 2:
            AICoreAnimation.draw(
                painter, center, radius, time_value, core_progress, reduced
            )
        if AnimationKind.ENERGY_RINGS in self.enabled_effects and phase >= 2:
            self._rings(painter, center, radius, time_value)
        if AnimationKind.AI_BRAIN in self.enabled_effects and phase >= 3:
            self._brain(painter, center, radius, time_value, phase_alpha)
        if AnimationKind.NEURAL_NODES in self.enabled_effects and phase >= 3:
            self._neural_nodes(painter, center, radius, time_value)
        if AnimationKind.ELECTRICITY in self.enabled_effects and phase >= 2:
            self._electricity(painter, center, radius, time_value)
        if AnimationKind.SCANNER in self.enabled_effects and phase in (2, 3, 4):
            self._scanner(painter, center, radius, time_value)
        if AnimationKind.RADAR in self.enabled_effects:
            self._radar(painter, width, height, time_value)
        if AnimationKind.FLOATING_ELEMENTS in self.enabled_effects:
            self._floating(painter, width, height, time_value)
        if AnimationKind.WAVEFORM in self.enabled_effects:
            self._waveform(painter, center, radius, time_value, reduced)
        if AnimationKind.VOICE_VISUALIZER in self.enabled_effects:
            self._voice_visualizer(painter, center, radius, audio_level)
        if AnimationKind.GLOWING_LOGO in self.enabled_effects and phase >= 4:
            LogoRevealAnimation.draw(
                painter, QPointF(width * 0.5, height * 0.655),
                time_value, logo_progress, reduced,
            )
        if AnimationKind.LIGHT_SWEEP in self.enabled_effects and phase >= 4:
            self._light_sweep(painter, width, height, time_value, logo_progress)
        if AnimationKind.PORTAL in self.enabled_effects and phase >= 6:
            portal_progress = min(1.0, max(0.0, (phase - 6 + phase_progress) / 1.7))
            EnergyPortalAnimation.draw(
                painter, center, radius * 1.08,
                math.hypot(width, height) * 0.58,
                time_value, portal_progress, reduced,
            )
        if AnimationKind.LOADING_PROGRESS in self.enabled_effects:
            self._statuses(painter, width, height, statuses, time_value)
        if phase == 7:
            self._stage_label(painter, width, height, "DASHBOARD TRANSITION")
        else:
            self._stage_label(painter, width, height, (
                "DARK AWAKENING", "DIGITAL PARTICLES", "AI CORE FORMATION",
                "NEURAL BRAIN", "DEVA AI REVEAL", "SYSTEM INITIALIZATION",
                "ENERGY PORTAL", "DASHBOARD TRANSITION",
            )[phase])

    @staticmethod
    def _ambient(painter: QPainter, width: float, height: float, time_value: float) -> None:
        painter.setPen(Qt.PenStyle.NoPen)
        for index in range(34):
            x = ((index * 0.618 + time_value * 0.006 * (1 + index % 3)) % 1) * width
            y = ((index * 0.382 + 0.17 * (index % 4)) % 1) * height
            alpha = 15 + int(12 * (0.5 + 0.5 * math.sin(time_value + index)))
            painter.setBrush(QColor(80, 194, 255, alpha))
            painter.drawEllipse(QPointF(x, y), 1.0, 1.0)

    @staticmethod
    def _grid(painter: QPainter, width: float, height: float, opacity: float) -> None:
        step = 54
        alpha = int(19 * opacity)
        painter.setPen(QPen(QColor(0, 135, 205, alpha), 0.7))
        for x in range(0, int(width), step):
            painter.drawLine(x, 0, x, int(height))
        for y in range(0, int(height), step):
            painter.drawLine(0, y, int(width), y)
        painter.setPen(QPen(QColor(0, 196, 225, int(20 * opacity)), 1))
        for inset in (18, 34):
            painter.drawRect(QRectF(inset, inset, width - inset * 2, height - inset * 2))

    @staticmethod
    def _interface(painter: QPainter, width: float, height: float, time_value: float) -> None:
        margin = 28
        painter.setPen(QPen(QColor(0, 205, 236, 65), 1))
        painter.drawLine(margin, 58, margin + 74, 58)
        painter.drawLine(margin, 58, margin, 96)
        painter.drawLine(width - margin - 74, 58, width - margin, 58)
        painter.drawLine(width - margin, 58, width - margin, 96)
        painter.setFont(QFont("Consolas", 8))
        painter.setPen(QColor(84, 181, 214, 125))
        painter.drawText(margin, 48, "DEVA // NEURAL INTERFACE")
        painter.drawText(int(width - margin - 115), 48, "SYSTEM ONLINE")

    @staticmethod
    def _data_stream(painter: QPainter, width: float, height: float,
                     time_value: float) -> None:
        for side in (0, 1):
            x = width * (0.12 if side == 0 else 0.88)
            direction = 1 if side == 0 else -1
            for index in range(4):
                y = height * (0.22 + index * 0.15)
                travel = (time_value * 24 + index * 37 + side * 19) % 110
                painter.setPen(QPen(QColor(32, 176, 232, 33), 0.8))
                painter.drawLine(QPointF(x, y), QPointF(x + direction * travel, y))
                painter.setPen(QPen(QColor(101, 229, 255, 110), 1.2))
                painter.drawPoint(QPointF(x + direction * travel, y))

    def _draw_particles(self, painter: QPainter, width: float, height: float,
                        time_value: float) -> None:
        painter.setPen(Qt.PenStyle.NoPen)
        for particle in self.particles.particles:
            alpha = 45 + int(80 * (0.5 + 0.5 * math.sin(particle.phase)))
            painter.setBrush(QColor(57, 201, 255, alpha))
            painter.drawEllipse(
                QPointF(particle.x * width, particle.y * height),
                particle.radius, particle.radius,
            )

    @staticmethod
    def _rings(painter: QPainter, center: QPointF, radius: float,
               time_value: float) -> None:
        for index, (scale, color) in enumerate((
            (1.28, QColor(0, 193, 255, 83)),
            (1.52, QColor(86, 101, 255, 77)),
            (1.75, QColor(51, 173, 255, 50)),
        )):
            painter.save()
            painter.translate(center)
            painter.rotate(time_value * (12 + index * 7) * (-1 if index == 1 else 1))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(color, 1.1))
            rect = QRectF(-radius * scale, -radius * scale,
                          radius * scale * 2, radius * scale * 2)
            painter.drawArc(rect, (index * 83 + 18) * 16, 226 * 16)
            painter.drawArc(rect, (index * 83 + 268) * 16, 49 * 16)
            painter.restore()

    def _brain(self, painter: QPainter, center: QPointF, radius: float,
               time_value: float, opacity: float) -> None:
        points = self._brain_points(center, radius, time_value)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        for index, point in enumerate(points):
            for target_index in range(index + 1, min(index + 8, len(points))):
                target = points[target_index]
                distance = math.hypot(point.x() - target.x(), point.y() - target.y())
                if distance < radius * 0.43:
                    alpha = int(40 * (1 - distance / (radius * 0.43)) * opacity)
                    painter.setPen(QPen(QColor(44, 187, 255, alpha), 0.8))
                    painter.drawLine(point, target)
        path = QPainterPath()
        path.moveTo(center.x(), center.y() - radius * 0.7)
        path.cubicTo(center.x() - radius * 0.95, center.y() - radius * 0.75,
                     center.x() - radius * 0.95, center.y() + radius * 0.58,
                     center.x(), center.y() + radius * 0.68)
        path.cubicTo(center.x() + radius * 0.95, center.y() + radius * 0.58,
                     center.x() + radius * 0.95, center.y() - radius * 0.75,
                     center.x(), center.y() - radius * 0.7)
        painter.setPen(QPen(QColor(64, 214, 255, 95), 1.1))
        painter.drawPath(path)

    def _neural_nodes(self, painter: QPainter, center: QPointF, radius: float,
                      time_value: float) -> None:
        points = self._brain_points(center, radius, time_value)
        painter.setPen(Qt.PenStyle.NoPen)
        for index, point in enumerate(points):
            alpha = 75 + int(105 * (0.5 + 0.5 * math.sin(time_value * 2.4 + index)))
            painter.setBrush(QColor(112, 232, 255, alpha))
            painter.drawEllipse(point, 1.4, 1.4)

    def _brain_points(self, center: QPointF, radius: float,
                      time_value: float) -> list[QPointF]:
        angle = math.sin(time_value * 0.42) * 0.13
        depth = 0.88 + 0.12 * math.cos(time_value * 0.48)
        cosine, sine = math.cos(angle), math.sin(angle)
        points = []
        for x, y in self._brain_nodes:
            x *= depth
            points.append(QPointF(
                center.x() + (x * cosine - y * sine) * radius * 0.65,
                center.y() + (x * sine + y * cosine) * radius * 0.65,
            ))
        return points

    @staticmethod
    def _electricity(painter: QPainter, center: QPointF, radius: float,
                     time_value: float) -> None:
        for index in range(4):
            angle = time_value * 0.72 + index * math.pi / 2
            start = center + QPointF(math.cos(angle), math.sin(angle)) * radius * 0.78
            end = center + QPointF(math.cos(angle + 0.45), math.sin(angle + 0.45)) * radius * 1.05
            path = QPainterPath(start)
            for step in range(1, 5):
                ratio = step / 5
                jitter = math.sin(time_value * 7 + index * 11 + step * 4) * radius * 0.11
                point = start + (end - start) * ratio
                point += QPointF(-math.sin(angle) * jitter, math.cos(angle) * jitter)
                path.lineTo(point)
            path.lineTo(end)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(QColor(71, 191, 255, 95), 1.2))
            painter.drawPath(path)

    @staticmethod
    def _scanner(painter: QPainter, center: QPointF, radius: float,
                 time_value: float) -> None:
        angle = (time_value * 24) % 360
        painter.save()
        painter.translate(center)
        painter.rotate(angle)
        gradient = QLinearGradient(0, 0, radius, 0)
        gradient.setColorAt(0, QColor(0, 202, 255, 0))
        gradient.setColorAt(1, QColor(87, 224, 255, 95))
        painter.setPen(QPen(gradient, 1.2))
        painter.drawLine(QPointF(0, 0), QPointF(radius * 0.9, 0))
        painter.restore()

    @staticmethod
    def _radar(painter: QPainter, width: float, height: float,
               time_value: float) -> None:
        center = QPointF(width * 0.5, height * 0.385)
        radius = min(width, height) * 0.25
        angle = int(((time_value * 26) % 360) * 16)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(QColor(67, 184, 255, 24), 0.8))
        painter.drawEllipse(center, radius, radius)
        painter.setPen(QPen(QColor(80, 210, 255, 55), 1))
        painter.drawArc(QRectF(center.x() - radius, center.y() - radius,
                               radius * 2, radius * 2), angle, 42 * 16)

    @staticmethod
    def _floating(painter: QPainter, width: float, height: float,
                  time_value: float) -> None:
        painter.setFont(QFont("Consolas", 7))
        for index, label in enumerate(("SYNC", "NEURAL", "CORE", "LINK")):
            x = width * (0.15 + (index % 2) * 0.70)
            y = height * (0.34 + (index // 2) * 0.16)
            y += math.sin(time_value * 0.65 + index * 2) * 5
            painter.setPen(QColor(84, 191, 224, 60))
            painter.drawText(QPointF(x, y), label)

    @staticmethod
    def _waveform(painter: QPainter, center: QPointF, radius: float,
                  time_value: float, reduced_motion: bool) -> None:
        points = []
        for index in range(76):
            angle = math.tau * index / 76
            pulse = 0.025 if reduced_motion else 0.035 * math.sin(
                time_value * 1.3 + index * 0.47
            )
            r = radius * (1.95 + pulse)
            points.append(center + QPointF(math.cos(angle) * r, math.sin(angle) * r))
        path = QPainterPath(points[0])
        for point in points[1:]:
            path.lineTo(point)
        path.closeSubpath()
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(QColor(72, 198, 255, 48), 1))
        painter.drawPath(path)

    @staticmethod
    def _voice_visualizer(painter: QPainter, center: QPointF, radius: float,
                          audio_level: float) -> None:
        baseline = center.y() + radius * 2.18
        width = radius * 1.34
        painter.setPen(QPen(QColor(51, 184, 255, 75), 1))
        for index in range(42):
            x = center.x() - width + 2 * width * index / 41
            profile = 0.25 + 0.75 * abs(math.sin(index * 0.49))
            height = 1.5 + min(1.0, max(0.0, audio_level)) * profile * 12
            painter.drawLine(QPointF(x, baseline - height),
                             QPointF(x, baseline + height))

    @staticmethod
    def _light_sweep(painter: QPainter, width: float, height: float,
                     time_value: float, progress: float) -> None:
        sweep = ((time_value * 130) % 540) - 40
        gradient = QLinearGradient(sweep - 60, height * 0.64,
                                   sweep + 60, height * 0.69)
        gradient.setColorAt(0, QColor(0, 220, 255, 0))
        gradient.setColorAt(0.5, QColor(102, 236, 255, int(55 * progress)))
        gradient.setColorAt(1, QColor(0, 220, 255, 0))
        painter.fillRect(QRectF(0, height * 0.63, width, height * 0.11), gradient)

    @staticmethod
    def _statuses(painter: QPainter, width: float, height: float,
                  statuses: dict[str, tuple[str, str]], time_value: float) -> None:
        entries = (
            ("LOADING AI CORE", "AI CORE"),
            ("INITIALIZING NEURAL NETWORK", "NEURAL NETWORK"),
            ("CONNECTING AI MODULES", "AI MODULES"),
            ("LOADING MEMORY SYSTEM", "MEMORY SYSTEM"),
            ("INITIALIZING VOICE ENGINE", "VOICE ENGINE"),
            ("LOADING AGENT SYSTEM", "AGENT SYSTEM"),
            ("PREPARING DASHBOARD", "DASHBOARD"),
        )
        font_size = 7
        painter.setFont(QFont("Consolas", font_size))
        panel_width = min(650.0, width * 0.84)
        column_width = panel_width / 2
        start_x = (width - panel_width) / 2
        start_y = height * 0.754
        row_gap = 21
        for index, (label, key) in enumerate(entries):
            column = 0 if index < 4 else 1
            row = index if index < 4 else index - 4
            x = start_x + column * column_width
            y = start_y + row * row_gap
            state, detail = statuses.get(key, ("WAITING", ""))
            state = state.upper()
            if state == "READY":
                color = QColor(68, 235, 180, 210)
                mark = "●"
            elif state == "ERROR":
                color = QColor(255, 75, 106, 235)
                mark = "!"
            elif state in {"LOADING", "CONNECTING", "RECONNECTING"}:
                color = QColor(90, 205, 255, 225)
                mark = "◌"
            else:
                color = QColor(104, 137, 157, 145)
                mark = "·"
            painter.setPen(color)
            painter.drawText(QPointF(x, y), f"{mark}  {label}")
            painter.setPen(QColor(color.red(), color.green(), color.blue(), 130))
            painter.drawText(QPointF(x + column_width * 0.60, y), state)
            if detail and state == "ERROR":
                painter.setFont(QFont("Consolas", max(6, font_size - 2)))
                painter.setPen(QColor(255, 109, 128, 170))
                painter.drawText(QPointF(x, y + 11), detail[:34])
                painter.setFont(QFont("Consolas", font_size))

    @staticmethod
    def _stage_label(painter: QPainter, width: float, height: float, text: str) -> None:
        painter.setFont(QFont("Consolas", 8, QFont.Weight.DemiBold))
        painter.setPen(QColor(93, 174, 204, 150))
        painter.drawText(QRectF(0, height * 0.706, width, 18),
                         Qt.AlignmentFlag.AlignCenter, text)


class StartupAnimationCanvas(QWidget):
    def __init__(self, reduced_motion: bool = False, low_performance: bool = False,
                 parent: QWidget | None = None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent, True)
        self.library = AnimationLibrary(reduced_motion, low_performance)
        self.elapsed = 0.0
        self.phase = 0
        self.phase_progress = 0.0
        self.audio_level = 0.0
        self.statuses: dict[str, tuple[str, str]] = {}

    def set_statuses(self, statuses: dict[str, tuple[str, str]]) -> None:
        self.statuses = dict(statuses)
        self.update()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillRect(self.rect(), QColor(2, 5, 13))
        self.library.render(
            painter, self.width(), self.height(), self.elapsed, self.phase,
            self.phase_progress, self.statuses, self.audio_level,
        )
        painter.end()


class DashboardTransitionManager(QObject):
    def __init__(self, window: QWidget):
        super().__init__(window)
        self.window = window
        self._animation: QPropertyAnimation | None = None

    def reveal(self, animate: bool = True) -> None:
        self.window.showMaximized()
        if not animate:
            return
        effect = QGraphicsOpacityEffect(self.window)
        effect.setOpacity(0.0)
        self.window.setGraphicsEffect(effect)
        animation = QPropertyAnimation(effect, b"opacity", self)
        animation.setDuration(460)
        animation.setStartValue(0.0)
        animation.setEndValue(1.0)
        animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        animation.finished.connect(lambda: self.window.setGraphicsEffect(None))
        self._animation = animation
        animation.start()

    def stop(self) -> None:
        if self._animation is not None:
            self._animation.stop()


class StartupScreen(QWidget):
    def __init__(self, reduced_motion: bool, low_performance: bool,
                 skip_callback: Callable[[], None]):
        super().__init__(None, Qt.WindowType.FramelessWindowHint)
        self.setWindowTitle("DEVA AI OS")
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, False)
        self.setStyleSheet("background: #02050d;")
        self.canvas = StartupAnimationCanvas(reduced_motion, low_performance, self)
        self.skip_button = QPushButton("SKIP INTRO  ›", self)
        self.skip_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.skip_button.setFont(QFont("Consolas", 9, QFont.Weight.DemiBold))
        self.skip_button.setStyleSheet(
            "QPushButton { color: #86dfff; background: rgba(3,15,28,190); "
            "border: 1px solid rgba(0,180,235,100); border-radius: 3px; "
            "padding: 8px 14px; } QPushButton:hover { color: #e5fbff; "
            "border-color: #00d9ff; background: rgba(0,36,56,220); }"
        )
        self.skip_button.clicked.connect(skip_callback)
        self._skip_shortcut = QShortcut(QKeySequence("Escape"), self)
        self._skip_shortcut.activated.connect(skip_callback)

    def resizeEvent(self, event) -> None:
        self.canvas.setGeometry(self.rect())
        self.skip_button.adjustSize()
        self.skip_button.move(
            self.width() - self.skip_button.width() - 32,
            self.height() - self.skip_button.height() - 24,
        )
        super().resizeEvent(event)


class StartupAnimationManager(QObject):
    status_changed = pyqtSignal(str, str, str)
    audio_level_changed = pyqtSignal(float)

    _DURATION = 7.6
    _LABELS = (
        "AI CORE", "NEURAL NETWORK", "AI MODULES", "MEMORY SYSTEM",
        "VOICE ENGINE", "AGENT SYSTEM", "DASHBOARD",
    )

    def __init__(self, window: QWidget, enabled: bool = True,
                 reduced_motion: bool = False, low_performance: bool = False):
        super().__init__(window)
        self.window = window
        self.enabled = bool(enabled)
        self.reduced_motion = bool(reduced_motion)
        self.low_performance = bool(low_performance)
        self._statuses = {label: ("WAITING", "") for label in self._LABELS}
        self._statuses["DASHBOARD"] = ("READY", "")
        self._started_at = 0.0
        self._last_tick = 0.0
        self._finished = False
        self._fade: QPropertyAnimation | None = None
        self._transition = DashboardTransitionManager(window)
        self.screen: StartupScreen | None = None
        self._timer = QTimer(self)
        self._timer.setTimerType(Qt.TimerType.PreciseTimer)
        self._timer.setInterval(50 if low_performance else 16)
        self._timer.timeout.connect(self._tick)
        self.status_changed.connect(self._apply_status)
        self.audio_level_changed.connect(self._apply_audio_level)

    def start(self) -> None:
        if not self.enabled:
            self._finish(animate=False)
            return
        if self.reduced_motion:
            self._finish(animate=False)
            return
        self.screen = StartupScreen(
            self.reduced_motion, self.low_performance, self.skip_intro
        )
        self.screen.canvas.set_statuses(self._statuses)
        primary = QApplication.primaryScreen()
        if primary is not None:
            self.screen.setGeometry(primary.geometry())
        self.screen.showFullScreen()
        self._started_at = time.monotonic()
        self._last_tick = self._started_at
        self._timer.start()

    def set_status(self, name: str, state: str, detail: str = "") -> None:
        self.status_changed.emit(
            str(name).strip().upper(),
            str(state).strip().upper(),
            str(detail).replace("\n", " ")[:42],
        )

    def set_audio_level(self, level: float) -> None:
        try:
            self.audio_level_changed.emit(min(1.0, max(0.0, float(level))))
        except (TypeError, ValueError):
            return

    def set_effect_enabled(self, kind: AnimationKind | str, enabled: bool) -> None:
        if self.screen is not None:
            self.screen.canvas.library.set_enabled(kind, enabled)
            self.screen.canvas.update()

    @pyqtSlot(float)
    def _apply_audio_level(self, level: float) -> None:
        if self.screen is not None:
            self.screen.canvas.audio_level = level

    @pyqtSlot(str, str, str)
    def _apply_status(self, name: str, state: str, detail: str) -> None:
        if name not in self._statuses:
            return
        if state not in {"WAITING", "LOADING", "CONNECTING", "RECONNECTING",
                         "READY", "ERROR"}:
            invalid_state = state
            state = "ERROR"
            detail = f"Unknown state: {invalid_state}"
        self._statuses[name] = (state, detail)
        if self.screen is not None:
            self.screen.canvas.set_statuses(self._statuses)

    @pyqtSlot()
    def _tick(self) -> None:
        if self.screen is None or self._finished:
            return
        now = time.monotonic()
        delta = now - self._last_tick
        self._last_tick = now
        canvas = self.screen.canvas
        canvas.elapsed = min(self._DURATION, now - self._started_at)
        phase_position = canvas.elapsed / (self._DURATION / 8)
        canvas.phase = min(7, int(phase_position))
        canvas.phase_progress = phase_position % 1.0
        canvas.library.particles.step(delta, self.reduced_motion)
        canvas.update()
        if canvas.elapsed >= self._DURATION:
            self._finish(animate=True)

    @pyqtSlot()
    def skip_intro(self) -> None:
        self._finish(animate=True)

    def _finish(self, animate: bool) -> None:
        if self._finished:
            return
        self._finished = True
        self._timer.stop()
        screen = self.screen
        if screen is None:
            self._transition.reveal(animate=animate)
            return
        if not animate:
            screen.hide()
            screen.deleteLater()
            self.screen = None
            self._transition.reveal(animate=False)
            return
        effect = QGraphicsOpacityEffect(screen)
        screen.setGraphicsEffect(effect)
        animation = QPropertyAnimation(effect, b"opacity", self)
        animation.setDuration(150 if self.reduced_motion else 420)
        animation.setStartValue(1.0)
        animation.setEndValue(0.0)
        animation.setEasingCurve(QEasingCurve.Type.InOutCubic)

        def reveal_dashboard() -> None:
            screen.hide()
            screen.deleteLater()
            self.screen = None
            self._transition.reveal(animate=True)

        animation.finished.connect(reveal_dashboard)
        self._fade = animation
        animation.start()

    def close(self) -> None:
        self._timer.stop()
        if self._fade is not None:
            self._fade.stop()
        self._transition.stop()
        if self.screen is not None:
            self.screen.hide()
            self.screen.deleteLater()
            self.screen = None
