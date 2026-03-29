#include <Geode/Geode.hpp>
#include <Geode/modify/PlayLayer.hpp>

#include <ctime>
#include <fstream>
#include <string>

using namespace geode::prelude;

namespace {
std::string gameModeFromPlayer(PlayerObject* player) {
    if (player->m_isShip) return "ship";
    if (player->m_isBall) return "ball";
    if (player->m_isBird) return "ufo";
    if (player->m_isDart) return "wave";
    if (player->m_isRobot) return "robot";
    if (player->m_isSpider) return "spider";
    return "cube";
}
}

class $modify(EliminationLogger, PlayLayer) {
    void destroyPlayer(PlayerObject* player, GameObject* source) {
        PlayLayer::destroyPlayer(player, source);
        if (!player) return;

        auto levelId = this->m_level ? this->m_level->m_levelID.value() : 0;
        auto attempt = this->m_attempts;
        auto xPosition = player->getPositionX();
        auto mode = gameModeFromPlayer(player);
        auto unixTs = static_cast<long long>(std::time(nullptr));

        // JSONL keeps logging simple and robust for real-time ingestion.
        auto logPath = Mod::get()->getSaveDir() / "gd_elimination_log.jsonl";
        std::ofstream out(logPath.string(), std::ios::app);
        if (!out.is_open()) return;

        out << "{"
            << "\"level_id\":" << levelId << ","
            << "\"timestamp\":" << unixTs << ","
            << "\"x_position\":" << xPosition << ","
            << "\"game_mode\":\"" << mode << "\","
            << "\"attempt\":" << attempt
            << "}\n";
    }
};
