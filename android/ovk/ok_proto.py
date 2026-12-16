"""Протокол игры Overkings - сгенерировано tools/gen_proto.py из OverkingsClientSerial.as. Не править руками."""
from .proto_rt import Arr, BaseSerial, eid, enum_, isnan_

SERIALS_CRC = 924850281   # OverkingsClientSerial.getCRC(): версия протокола, шлётся при входе

OPCODES = {
    1366410352: ('CommandFailedReply', 'read_lmbrd_commands_CommandFailedReply', 'write_lmbrd_commands_CommandFailedReply'),
    1364561185: ('ServiceCommand', 'read_lmbrd_commands_ServiceCommand', 'write_lmbrd_commands_ServiceCommand'),
    521566295: ('ServiceReply', 'read_lmbrd_commands_ServiceReply', 'write_lmbrd_commands_ServiceReply'),
    103211846: ('ServiceId', 'read_lmbrd_core_ServiceId', 'write_lmbrd_core_ServiceId'),
    398145463: ('SequencedPacketImpl', 'read_lmbrd_zn_cluster_dto_SequencedPacketImpl', 'write_lmbrd_zn_cluster_dto_SequencedPacketImpl'),
    485809860: ('UUID', 'read_lmbrd_zn_serial_UUID', 'write_lmbrd_zn_serial_UUID'),
    1023947117: ('CommandExecutedReply', 'read_ru_bdirect_overkings_cmd_CommandExecutedReply', 'write_ru_bdirect_overkings_cmd_CommandExecutedReply'),
    1398673079: ('CommandExecutedTimedReply', 'read_ru_bdirect_overkings_cmd_CommandExecutedTimedReply', 'write_ru_bdirect_overkings_cmd_CommandExecutedTimedReply'),
    1262646641: ('CommandSuccessReply', 'read_ru_bdirect_overkings_cmd_CommandSuccessReply', 'write_ru_bdirect_overkings_cmd_CommandSuccessReply'),
    430936776: ('CommandSuccessTimedReply', 'read_ru_bdirect_overkings_cmd_CommandSuccessTimedReply', 'write_ru_bdirect_overkings_cmd_CommandSuccessTimedReply'),
    1772187947: ('AbstractLoginCommand', 'read_ru_bdirect_overkings_cmd_account_AbstractLoginCommand', 'write_ru_bdirect_overkings_cmd_account_AbstractLoginCommand'),
    334226634: ('ApplySecurityCodeCommand', 'read_ru_bdirect_overkings_cmd_account_ApplySecurityCodeCommand', 'write_ru_bdirect_overkings_cmd_account_ApplySecurityCodeCommand'),
    1030228978: ('ApplySecurityCodeReply', 'read_ru_bdirect_overkings_cmd_account_ApplySecurityCodeReply', 'write_ru_bdirect_overkings_cmd_account_ApplySecurityCodeReply'),
    1897937485: ('ExternalFriendOnlineNotify', 'read_ru_bdirect_overkings_cmd_account_ExternalFriendOnlineNotify', 'write_ru_bdirect_overkings_cmd_account_ExternalFriendOnlineNotify'),
    517535434: ('ExternalFriendsStateNotify', 'read_ru_bdirect_overkings_cmd_account_ExternalFriendsStateNotify', 'write_ru_bdirect_overkings_cmd_account_ExternalFriendsStateNotify'),
    1416103994: ('GetNewAuthTokenCommand', 'read_ru_bdirect_overkings_cmd_account_GetNewAuthTokenCommand', 'write_ru_bdirect_overkings_cmd_account_GetNewAuthTokenCommand'),
    1885932124: ('GetNewAuthTokenReply', 'read_ru_bdirect_overkings_cmd_account_GetNewAuthTokenReply', 'write_ru_bdirect_overkings_cmd_account_GetNewAuthTokenReply'),
    319279017: ('GetRegisteredCharactersCommand', 'read_ru_bdirect_overkings_cmd_account_GetRegisteredCharactersCommand', 'write_ru_bdirect_overkings_cmd_account_GetRegisteredCharactersCommand'),
    924502399: ('LoginAccountInfo', 'read_ru_bdirect_overkings_cmd_account_LoginAccountInfo', 'write_ru_bdirect_overkings_cmd_account_LoginAccountInfo'),
    1243872137: ('LoginCommand', 'read_ru_bdirect_overkings_cmd_account_LoginCommand', 'write_ru_bdirect_overkings_cmd_account_LoginCommand'),
    873088168: ('LoginReply', 'read_ru_bdirect_overkings_cmd_account_LoginReply', 'write_ru_bdirect_overkings_cmd_account_LoginReply'),
    957697117: ('SetConnectionInfo', 'read_ru_bdirect_overkings_cmd_account_SetConnectionInfo', 'write_ru_bdirect_overkings_cmd_account_SetConnectionInfo'),
    813709027: ('ChangeSocialEnabledCommand', 'read_ru_bdirect_overkings_cmd_admin_ChangeSocialEnabledCommand', 'write_ru_bdirect_overkings_cmd_admin_ChangeSocialEnabledCommand'),
    657548127: ('CleanupSocialCommand', 'read_ru_bdirect_overkings_cmd_admin_CleanupSocialCommand', 'write_ru_bdirect_overkings_cmd_admin_CleanupSocialCommand'),
    1206268629: ('ReportCharacterCommand', 'read_ru_bdirect_overkings_cmd_admin_ReportCharacterCommand', 'write_ru_bdirect_overkings_cmd_admin_ReportCharacterCommand'),
    313455019: ('UndampCharacterCommand', 'read_ru_bdirect_overkings_cmd_admin_UndampCharacterCommand', 'write_ru_bdirect_overkings_cmd_admin_UndampCharacterCommand'),
    1419979432: ('EnterRegionNotify', 'read_ru_bdirect_overkings_cmd_advmap_EnterRegionNotify', 'write_ru_bdirect_overkings_cmd_advmap_EnterRegionNotify'),
    1750230102: ('EnterWorldCommand', 'read_ru_bdirect_overkings_cmd_advmap_EnterWorldCommand', 'write_ru_bdirect_overkings_cmd_advmap_EnterWorldCommand'),
    765716413: ('EnterWorldCommandTrialParams', 'read_ru_bdirect_overkings_cmd_advmap_EnterWorldCommandTrialParams', 'write_ru_bdirect_overkings_cmd_advmap_EnterWorldCommandTrialParams'),
    1635283247: ('EnterWorldReply', 'read_ru_bdirect_overkings_cmd_advmap_EnterWorldReply', 'write_ru_bdirect_overkings_cmd_advmap_EnterWorldReply'),
    2094108759: ('GetNPCStatusesCommand', 'read_ru_bdirect_overkings_cmd_advmap_GetNPCStatusesCommand', 'write_ru_bdirect_overkings_cmd_advmap_GetNPCStatusesCommand'),
    1044337543: ('GetNPCStatusesReply', 'read_ru_bdirect_overkings_cmd_advmap_GetNPCStatusesReply', 'write_ru_bdirect_overkings_cmd_advmap_GetNPCStatusesReply'),
    1228359335: ('GetPortalInfoCommand', 'read_ru_bdirect_overkings_cmd_advmap_GetPortalInfoCommand', 'write_ru_bdirect_overkings_cmd_advmap_GetPortalInfoCommand'),
    207205515: ('GetPortalInfoReply', 'read_ru_bdirect_overkings_cmd_advmap_GetPortalInfoReply', 'write_ru_bdirect_overkings_cmd_advmap_GetPortalInfoReply'),
    323979758: ('GetServiceInfo', 'read_ru_bdirect_overkings_cmd_advmap_GetServiceInfo', 'write_ru_bdirect_overkings_cmd_advmap_GetServiceInfo'),
    569762436: ('GetServiceInfoReply', 'read_ru_bdirect_overkings_cmd_advmap_GetServiceInfoReply', 'write_ru_bdirect_overkings_cmd_advmap_GetServiceInfoReply'),
    1397524806: ('GetTeleportableServicesCommand', 'read_ru_bdirect_overkings_cmd_advmap_GetTeleportableServicesCommand', 'write_ru_bdirect_overkings_cmd_advmap_GetTeleportableServicesCommand'),
    1548436410: ('GetTeleportableServicesReply', 'read_ru_bdirect_overkings_cmd_advmap_GetTeleportableServicesReply', 'write_ru_bdirect_overkings_cmd_advmap_GetTeleportableServicesReply'),
    965336266: ('GetTurnPointsConsumptionCommand', 'read_ru_bdirect_overkings_cmd_advmap_GetTurnPointsConsumptionCommand', 'write_ru_bdirect_overkings_cmd_advmap_GetTurnPointsConsumptionCommand'),
    1133956728: ('GetTurnPointsConsumptionReply', 'read_ru_bdirect_overkings_cmd_advmap_GetTurnPointsConsumptionReply', 'write_ru_bdirect_overkings_cmd_advmap_GetTurnPointsConsumptionReply'),
    779200754: ('LocationLevelInvalidNotify', 'read_ru_bdirect_overkings_cmd_advmap_LocationLevelInvalidNotify', 'write_ru_bdirect_overkings_cmd_advmap_LocationLevelInvalidNotify'),
    1512308832: ('MapLoadedCommand', 'read_ru_bdirect_overkings_cmd_advmap_MapLoadedCommand', 'write_ru_bdirect_overkings_cmd_advmap_MapLoadedCommand'),
    714993483: ('MovementCommand', 'read_ru_bdirect_overkings_cmd_advmap_MovementCommand', 'write_ru_bdirect_overkings_cmd_advmap_MovementCommand'),
    276270032: ('MovementReply', 'read_ru_bdirect_overkings_cmd_advmap_MovementReply', 'write_ru_bdirect_overkings_cmd_advmap_MovementReply'),
    1427540286: ('SetCurrentNodeNotify', 'read_ru_bdirect_overkings_cmd_advmap_SetCurrentNodeNotify', 'write_ru_bdirect_overkings_cmd_advmap_SetCurrentNodeNotify'),
    2063970498: ('StopMovementCommand', 'read_ru_bdirect_overkings_cmd_advmap_StopMovementCommand', 'write_ru_bdirect_overkings_cmd_advmap_StopMovementCommand'),
    2028124691: ('UpdateTurnPointsNotify', 'read_ru_bdirect_overkings_cmd_advmap_UpdateTurnPointsNotify', 'write_ru_bdirect_overkings_cmd_advmap_UpdateTurnPointsNotify'),
    1325020967: ('AuctionSearchCommand', 'read_ru_bdirect_overkings_cmd_auction_AuctionSearchCommand', 'write_ru_bdirect_overkings_cmd_auction_AuctionSearchCommand'),
    692016635: ('AuctionSearchReply', 'read_ru_bdirect_overkings_cmd_auction_AuctionSearchReply', 'write_ru_bdirect_overkings_cmd_auction_AuctionSearchReply'),
    903621516: ('CreateBidCommand', 'read_ru_bdirect_overkings_cmd_auction_CreateBidCommand', 'write_ru_bdirect_overkings_cmd_auction_CreateBidCommand'),
    615797662: ('CreateLotCommand', 'read_ru_bdirect_overkings_cmd_auction_CreateLotCommand', 'write_ru_bdirect_overkings_cmd_auction_CreateLotCommand'),
    210878962: ('GetCreateLotPriceCommand', 'read_ru_bdirect_overkings_cmd_auction_GetCreateLotPriceCommand', 'write_ru_bdirect_overkings_cmd_auction_GetCreateLotPriceCommand'),
    197344642: ('GetCreateLotPriceReply', 'read_ru_bdirect_overkings_cmd_auction_GetCreateLotPriceReply', 'write_ru_bdirect_overkings_cmd_auction_GetCreateLotPriceReply'),
    1334372810: ('LotCanceledNotify', 'read_ru_bdirect_overkings_cmd_auction_LotCanceledNotify', 'write_ru_bdirect_overkings_cmd_auction_LotCanceledNotify'),
    821981452: ('LotExpiredNotify', 'read_ru_bdirect_overkings_cmd_auction_LotExpiredNotify', 'write_ru_bdirect_overkings_cmd_auction_LotExpiredNotify'),
    1128102039: ('LotOperationCommand', 'read_ru_bdirect_overkings_cmd_auction_LotOperationCommand', 'write_ru_bdirect_overkings_cmd_auction_LotOperationCommand'),
    117276821: ('LotOperationReply', 'read_ru_bdirect_overkings_cmd_auction_LotOperationReply', 'write_ru_bdirect_overkings_cmd_auction_LotOperationReply'),
    1534849734: ('LotSoldNotify', 'read_ru_bdirect_overkings_cmd_auction_LotSoldNotify', 'write_ru_bdirect_overkings_cmd_auction_LotSoldNotify'),
    1549452634: ('LotWonNotify', 'read_ru_bdirect_overkings_cmd_auction_LotWonNotify', 'write_ru_bdirect_overkings_cmd_auction_LotWonNotify'),
    774771810: ('OutbiddedNotify', 'read_ru_bdirect_overkings_cmd_auction_OutbiddedNotify', 'write_ru_bdirect_overkings_cmd_auction_OutbiddedNotify'),
    1776492323: ('RemoveLotCommand', 'read_ru_bdirect_overkings_cmd_auction_RemoveLotCommand', 'write_ru_bdirect_overkings_cmd_auction_RemoveLotCommand'),
    386537976: ('BuyBankSlotCommand', 'read_ru_bdirect_overkings_cmd_bank_BuyBankSlotCommand', 'write_ru_bdirect_overkings_cmd_bank_BuyBankSlotCommand'),
    921838077: ('BuyBankSlotReply', 'read_ru_bdirect_overkings_cmd_bank_BuyBankSlotReply', 'write_ru_bdirect_overkings_cmd_bank_BuyBankSlotReply'),
    27667529: ('MoveSharedBankItemCommand', 'read_ru_bdirect_overkings_cmd_bank_MoveSharedBankItemCommand', 'write_ru_bdirect_overkings_cmd_bank_MoveSharedBankItemCommand'),
    2087772691: ('BuyCastleBankSlotCommand', 'read_ru_bdirect_overkings_cmd_bank_castle_BuyCastleBankSlotCommand', 'write_ru_bdirect_overkings_cmd_bank_castle_BuyCastleBankSlotCommand'),
    1196824867: ('CastleBankChangedNotify', 'read_ru_bdirect_overkings_cmd_bank_castle_CastleBankChangedNotify', 'write_ru_bdirect_overkings_cmd_bank_castle_CastleBankChangedNotify'),
    1837189721: ('GetCastleBankStateCommand', 'read_ru_bdirect_overkings_cmd_bank_castle_GetCastleBankStateCommand', 'write_ru_bdirect_overkings_cmd_bank_castle_GetCastleBankStateCommand'),
    1418711256: ('GetCastleBankStateReply', 'read_ru_bdirect_overkings_cmd_bank_castle_GetCastleBankStateReply', 'write_ru_bdirect_overkings_cmd_bank_castle_GetCastleBankStateReply'),
    426016282: ('MoveCastleBankItemCommand', 'read_ru_bdirect_overkings_cmd_bank_castle_MoveCastleBankItemCommand', 'write_ru_bdirect_overkings_cmd_bank_castle_MoveCastleBankItemCommand'),
    643838405: ('TransferMoneyToCastleBankCommand', 'read_ru_bdirect_overkings_cmd_bank_castle_TransferMoneyToCastleBankCommand', 'write_ru_bdirect_overkings_cmd_bank_castle_TransferMoneyToCastleBankCommand'),
    1141893348: ('ClanBankChangedNotify', 'read_ru_bdirect_overkings_cmd_bank_clan_ClanBankChangedNotify', 'write_ru_bdirect_overkings_cmd_bank_clan_ClanBankChangedNotify'),
    677903062: ('GetClanBankStateCommand', 'read_ru_bdirect_overkings_cmd_bank_clan_GetClanBankStateCommand', 'write_ru_bdirect_overkings_cmd_bank_clan_GetClanBankStateCommand'),
    567911083: ('GetClanBankStateReply', 'read_ru_bdirect_overkings_cmd_bank_clan_GetClanBankStateReply', 'write_ru_bdirect_overkings_cmd_bank_clan_GetClanBankStateReply'),
    1114566561: ('MoveClanBankItemCommand', 'read_ru_bdirect_overkings_cmd_bank_clan_MoveClanBankItemCommand', 'write_ru_bdirect_overkings_cmd_bank_clan_MoveClanBankItemCommand'),
    296112932: ('TransferMoneyToClanBankCommand', 'read_ru_bdirect_overkings_cmd_bank_clan_TransferMoneyToClanBankCommand', 'write_ru_bdirect_overkings_cmd_bank_clan_TransferMoneyToClanBankCommand'),
    1878850964: ('AbilityTerminateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_AbilityTerminateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_AbilityTerminateNotify'),
    47341598: ('AttackAllyCommand', 'read_ru_bdirect_overkings_cmd_battlefield_AttackAllyCommand', 'write_ru_bdirect_overkings_cmd_battlefield_AttackAllyCommand'),
    1349534585: ('BattlefieldAbilityTear', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAbilityTear', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAbilityTear'),
    1821941619: ('BattlefieldAbilityUpdate', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAbilityUpdate', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAbilityUpdate'),
    198328551: ('BattlefieldAirCreateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirCreateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirCreateNotify'),
    1501430502: ('BattlefieldAirDeleteNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirDeleteNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirDeleteNotify'),
    1599724036: ('BattlefieldAirUpdateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirUpdateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirUpdateNotify'),
    1366373820: ('BattlefieldBagCommand', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldBagCommand', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldBagCommand'),
    387868189: ('BattlefieldBossDropLockedNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldBossDropLockedNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldBossDropLockedNotify'),
    1007592846: ('BattlefieldCloseNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldCloseNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldCloseNotify'),
    1574261087: ('BattlefieldConsumeNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldConsumeNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldConsumeNotify'),
    1257253004: ('BattlefieldDeathNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldDeathNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldDeathNotify'),
    1890957539: ('BattlefieldDraw', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldDraw', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldDraw'),
    1098139434: ('BattlefieldExitSpectatorCommand', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldExitSpectatorCommand', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldExitSpectatorCommand'),
    112556787: ('BattlefieldGetBuffsCommand', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetBuffsCommand', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetBuffsCommand'),
    811174113: ('BattlefieldGetBuffsReply', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetBuffsReply', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetBuffsReply'),
    245826371: ('BattlefieldGetCharStateReply', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetCharStateReply', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetCharStateReply'),
    1592164837: ('BattlefieldGroundObjectNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldGroundObjectNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldGroundObjectNotify'),
    1437574319: ('BattlefieldJoinCommand', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinCommand', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinCommand'),
    1569282874: ('BattlefieldJoinCompleteCommand', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinCompleteCommand', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinCompleteCommand'),
    258592315: ('BattlefieldJoinNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinNotify'),
    1535554717: ('BattlefieldJoinReply', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinReply', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinReply'),
    742281356: ('BattlefieldLeaveNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldLeaveNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldLeaveNotify'),
    636105907: ('BattlefieldLeaveReply', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldLeaveReply', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldLeaveReply'),
    7167721: ('BattlefieldPlayerEnteredNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerEnteredNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerEnteredNotify'),
    1381500052: ('BattlefieldPlayerLeaveNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerLeaveNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerLeaveNotify'),
    502537655: ('BattlefieldPlayerUpdateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerUpdateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerUpdateNotify'),
    1316396746: ('BattlefieldRespawnNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldRespawnNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldRespawnNotify'),
    1853749930: ('BattlefieldStatusPointsLockedNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldStatusPointsLockedNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldStatusPointsLockedNotify'),
    146579510: ('BattlefieldTouchCommand', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldTouchCommand', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldTouchCommand'),
    1487893229: ('BattlefieldUpdateCorpse', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldUpdateCorpse', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldUpdateCorpse'),
    1043571372: ('BattlefieldWarStateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BattlefieldWarStateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BattlefieldWarStateNotify'),
    1688943537: ('BossHitbarStateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BossHitbarStateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BossHitbarStateNotify'),
    1723561431: ('BossPhaseNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BossPhaseNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BossPhaseNotify'),
    1301049596: ('BoundedMicrogameNotify', 'read_ru_bdirect_overkings_cmd_battlefield_BoundedMicrogameNotify', 'write_ru_bdirect_overkings_cmd_battlefield_BoundedMicrogameNotify'),
    863679911: ('ChangeCooldownTimeNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ChangeCooldownTimeNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ChangeCooldownTimeNotify'),
    1338575448: ('ChangeFocusCommand', 'read_ru_bdirect_overkings_cmd_battlefield_ChangeFocusCommand', 'write_ru_bdirect_overkings_cmd_battlefield_ChangeFocusCommand'),
    762674988: ('ChangeRelationNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ChangeRelationNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ChangeRelationNotify'),
    1377474775: ('DifficultyAccessNotify', 'read_ru_bdirect_overkings_cmd_battlefield_DifficultyAccessNotify', 'write_ru_bdirect_overkings_cmd_battlefield_DifficultyAccessNotify'),
    1507454893: ('DifficultyActivatedNotify', 'read_ru_bdirect_overkings_cmd_battlefield_DifficultyActivatedNotify', 'write_ru_bdirect_overkings_cmd_battlefield_DifficultyActivatedNotify'),
    503793882: ('DropProbabilityChangedNotify', 'read_ru_bdirect_overkings_cmd_battlefield_DropProbabilityChangedNotify', 'write_ru_bdirect_overkings_cmd_battlefield_DropProbabilityChangedNotify'),
    456305142: ('DropReducedNotify', 'read_ru_bdirect_overkings_cmd_battlefield_DropReducedNotify', 'write_ru_bdirect_overkings_cmd_battlefield_DropReducedNotify'),
    4191582: ('DuelScoreNotify', 'read_ru_bdirect_overkings_cmd_battlefield_DuelScoreNotify', 'write_ru_bdirect_overkings_cmd_battlefield_DuelScoreNotify'),
    879903831: ('DuelTerminateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_DuelTerminateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_DuelTerminateNotify'),
    1595446426: ('DuelTimeNotify', 'read_ru_bdirect_overkings_cmd_battlefield_DuelTimeNotify', 'write_ru_bdirect_overkings_cmd_battlefield_DuelTimeNotify'),
    313509624: ('DuelWinNotify', 'read_ru_bdirect_overkings_cmd_battlefield_DuelWinNotify', 'write_ru_bdirect_overkings_cmd_battlefield_DuelWinNotify'),
    1060988973: ('ExpGrowthStoppedNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ExpGrowthStoppedNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ExpGrowthStoppedNotify'),
    338131480: ('FocusStateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_FocusStateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_FocusStateNotify'),
    1854453825: ('HateClassNotify', 'read_ru_bdirect_overkings_cmd_battlefield_HateClassNotify', 'write_ru_bdirect_overkings_cmd_battlefield_HateClassNotify'),
    1854470143: ('HitPointsNotify', 'read_ru_bdirect_overkings_cmd_battlefield_HitPointsNotify', 'write_ru_bdirect_overkings_cmd_battlefield_HitPointsNotify'),
    2098184620: ('InstantRespawnCommand', 'read_ru_bdirect_overkings_cmd_battlefield_InstantRespawnCommand', 'write_ru_bdirect_overkings_cmd_battlefield_InstantRespawnCommand'),
    139476252: ('InvalidPairedSurviveGroupNotify', 'read_ru_bdirect_overkings_cmd_battlefield_InvalidPairedSurviveGroupNotify', 'write_ru_bdirect_overkings_cmd_battlefield_InvalidPairedSurviveGroupNotify'),
    1165098443: ('LootAllyCommand', 'read_ru_bdirect_overkings_cmd_battlefield_LootAllyCommand', 'write_ru_bdirect_overkings_cmd_battlefield_LootAllyCommand'),
    877847393: ('LootingBetRequest', 'read_ru_bdirect_overkings_cmd_battlefield_LootingBetRequest', 'write_ru_bdirect_overkings_cmd_battlefield_LootingBetRequest'),
    644515203: ('LootingBetResult', 'read_ru_bdirect_overkings_cmd_battlefield_LootingBetResult', 'write_ru_bdirect_overkings_cmd_battlefield_LootingBetResult'),
    1371907815: ('LootingFinishedCommand', 'read_ru_bdirect_overkings_cmd_battlefield_LootingFinishedCommand', 'write_ru_bdirect_overkings_cmd_battlefield_LootingFinishedCommand'),
    1366875207: ('LootingResultNotify', 'read_ru_bdirect_overkings_cmd_battlefield_LootingResultNotify', 'write_ru_bdirect_overkings_cmd_battlefield_LootingResultNotify'),
    1150892998: ('LootingStateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_LootingStateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_LootingStateNotify'),
    1093594149: ('MageMicrogameNotify', 'read_ru_bdirect_overkings_cmd_battlefield_MageMicrogameNotify', 'write_ru_bdirect_overkings_cmd_battlefield_MageMicrogameNotify'),
    1487219586: ('MoveAllyCommand', 'read_ru_bdirect_overkings_cmd_battlefield_MoveAllyCommand', 'write_ru_bdirect_overkings_cmd_battlefield_MoveAllyCommand'),
    1210250569: ('MoveCommand', 'read_ru_bdirect_overkings_cmd_battlefield_MoveCommand', 'write_ru_bdirect_overkings_cmd_battlefield_MoveCommand'),
    1836052079: ('PlayerEnteredNotify', 'read_ru_bdirect_overkings_cmd_battlefield_PlayerEnteredNotify', 'write_ru_bdirect_overkings_cmd_battlefield_PlayerEnteredNotify'),
    674005005: ('PlayerSwallowedNotify', 'read_ru_bdirect_overkings_cmd_battlefield_PlayerSwallowedNotify', 'write_ru_bdirect_overkings_cmd_battlefield_PlayerSwallowedNotify'),
    693736659: ('PoisonStateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_PoisonStateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_PoisonStateNotify'),
    1253866696: ('PveFinishedNotify', 'read_ru_bdirect_overkings_cmd_battlefield_PveFinishedNotify', 'write_ru_bdirect_overkings_cmd_battlefield_PveFinishedNotify'),
    1520919636: ('ServiceExhaustionNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ServiceExhaustionNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ServiceExhaustionNotify'),
    813477900: ('SetTutorialModeCommand', 'read_ru_bdirect_overkings_cmd_battlefield_SetTutorialModeCommand', 'write_ru_bdirect_overkings_cmd_battlefield_SetTutorialModeCommand'),
    507740889: ('SiegeInfluenceNotify', 'read_ru_bdirect_overkings_cmd_battlefield_SiegeInfluenceNotify', 'write_ru_bdirect_overkings_cmd_battlefield_SiegeInfluenceNotify'),
    835914462: ('SiegeInfoNotify', 'read_ru_bdirect_overkings_cmd_battlefield_SiegeInfoNotify', 'write_ru_bdirect_overkings_cmd_battlefield_SiegeInfoNotify'),
    460501745: ('SorceressMicrogameNotify2', 'read_ru_bdirect_overkings_cmd_battlefield_SorceressMicrogameNotify2', 'write_ru_bdirect_overkings_cmd_battlefield_SorceressMicrogameNotify2'),
    1883106100: ('TestCommand', 'read_ru_bdirect_overkings_cmd_battlefield_TestCommand', 'write_ru_bdirect_overkings_cmd_battlefield_TestCommand'),
    1548164462: ('TournamentInfluenceNotify', 'read_ru_bdirect_overkings_cmd_battlefield_TournamentInfluenceNotify', 'write_ru_bdirect_overkings_cmd_battlefield_TournamentInfluenceNotify'),
    402692820: ('TournamentInfoNotify', 'read_ru_bdirect_overkings_cmd_battlefield_TournamentInfoNotify', 'write_ru_bdirect_overkings_cmd_battlefield_TournamentInfoNotify'),
    1196976296: ('TournamentItemsNotify', 'read_ru_bdirect_overkings_cmd_battlefield_TournamentItemsNotify', 'write_ru_bdirect_overkings_cmd_battlefield_TournamentItemsNotify'),
    2029094136: ('TracePath', 'read_ru_bdirect_overkings_cmd_battlefield_TracePath', 'write_ru_bdirect_overkings_cmd_battlefield_TracePath'),
    176208055: ('TutorialPauseCommand', 'read_ru_bdirect_overkings_cmd_battlefield_TutorialPauseCommand', 'write_ru_bdirect_overkings_cmd_battlefield_TutorialPauseCommand'),
    1432213618: ('UnitFocusableNotify', 'read_ru_bdirect_overkings_cmd_battlefield_UnitFocusableNotify', 'write_ru_bdirect_overkings_cmd_battlefield_UnitFocusableNotify'),
    1889674233: ('UnitStateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_UnitStateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_UnitStateNotify'),
    1959953537: ('UpdateCharPositionNotify', 'read_ru_bdirect_overkings_cmd_battlefield_UpdateCharPositionNotify', 'write_ru_bdirect_overkings_cmd_battlefield_UpdateCharPositionNotify'),
    1900227457: ('UpdateWarstateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_UpdateWarstateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_UpdateWarstateNotify'),
    508210656: ('VisiblePrototypesNotify', 'read_ru_bdirect_overkings_cmd_battlefield_VisiblePrototypesNotify', 'write_ru_bdirect_overkings_cmd_battlefield_VisiblePrototypesNotify'),
    1698456988: ('WaitPlayersNotify', 'read_ru_bdirect_overkings_cmd_battlefield_WaitPlayersNotify', 'write_ru_bdirect_overkings_cmd_battlefield_WaitPlayersNotify'),
    331400536: ('AbilityInfoCommand', 'read_ru_bdirect_overkings_cmd_battlefield_ability_AbilityInfoCommand', 'write_ru_bdirect_overkings_cmd_battlefield_ability_AbilityInfoCommand'),
    1465870008: ('AbilityInfoReply', 'read_ru_bdirect_overkings_cmd_battlefield_ability_AbilityInfoReply', 'write_ru_bdirect_overkings_cmd_battlefield_ability_AbilityInfoReply'),
    607675419: ('AbilityItemStateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ability_AbilityItemStateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ability_AbilityItemStateNotify'),
    1205522773: ('AbilityStateNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ability_AbilityStateNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ability_AbilityStateNotify'),
    1868465580: ('BuffInfo', 'read_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo', 'write_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo'),
    440338172: ('BuffNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ability_BuffNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ability_BuffNotify'),
    561644747: ('CastAbilityNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ability_CastAbilityNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ability_CastAbilityNotify'),
    1566646324: ('CastAbilityRequest', 'read_ru_bdirect_overkings_cmd_battlefield_ability_CastAbilityRequest', 'write_ru_bdirect_overkings_cmd_battlefield_ability_CastAbilityRequest'),
    366836154: ('CastImmuneNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ability_CastImmuneNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ability_CastImmuneNotify'),
    692724840: ('ConsumeAbilityRequest', 'read_ru_bdirect_overkings_cmd_battlefield_ability_ConsumeAbilityRequest', 'write_ru_bdirect_overkings_cmd_battlefield_ability_ConsumeAbilityRequest'),
    377468586: ('DamageNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ability_DamageNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ability_DamageNotify'),
    1316171803: ('DotInfo', 'read_ru_bdirect_overkings_cmd_battlefield_ability_DotInfo', 'write_ru_bdirect_overkings_cmd_battlefield_ability_DotInfo'),
    179329197: ('DotNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ability_DotNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ability_DotNotify'),
    74740428: ('SpendItemNotify', 'read_ru_bdirect_overkings_cmd_battlefield_ability_SpendItemNotify', 'write_ru_bdirect_overkings_cmd_battlefield_ability_SpendItemNotify'),
    912161092: ('CastleAuctionOutbidNotify', 'read_ru_bdirect_overkings_cmd_castles_CastleAuctionOutbidNotify', 'write_ru_bdirect_overkings_cmd_castles_CastleAuctionOutbidNotify'),
    436503740: ('CastleBankOverflowNotify', 'read_ru_bdirect_overkings_cmd_castles_CastleBankOverflowNotify', 'write_ru_bdirect_overkings_cmd_castles_CastleBankOverflowNotify'),
    2076800868: ('CastleNotify', 'read_ru_bdirect_overkings_cmd_castles_CastleNotify', 'write_ru_bdirect_overkings_cmd_castles_CastleNotify'),
    746887062: ('CastleSiegeFightStartedNotify', 'read_ru_bdirect_overkings_cmd_castles_CastleSiegeFightStartedNotify', 'write_ru_bdirect_overkings_cmd_castles_CastleSiegeFightStartedNotify'),
    911354377: ('CastleSiegeNotify', 'read_ru_bdirect_overkings_cmd_castles_CastleSiegeNotify', 'write_ru_bdirect_overkings_cmd_castles_CastleSiegeNotify'),
    2058968709: ('CastleSiegeResolvedNotify', 'read_ru_bdirect_overkings_cmd_castles_CastleSiegeResolvedNotify', 'write_ru_bdirect_overkings_cmd_castles_CastleSiegeResolvedNotify'),
    842292966: ('CastleSiegeStartedNotify', 'read_ru_bdirect_overkings_cmd_castles_CastleSiegeStartedNotify', 'write_ru_bdirect_overkings_cmd_castles_CastleSiegeStartedNotify'),
    91989558: ('ResourcePointAuctionCompletedNotify', 'read_ru_bdirect_overkings_cmd_castles_ResourcePointAuctionCompletedNotify', 'write_ru_bdirect_overkings_cmd_castles_ResourcePointAuctionCompletedNotify'),
    23798317: ('ResourcePointAuctionOutbidNotify', 'read_ru_bdirect_overkings_cmd_castles_ResourcePointAuctionOutbidNotify', 'write_ru_bdirect_overkings_cmd_castles_ResourcePointAuctionOutbidNotify'),
    1809109261: ('ResourcePointCaptureResolvedNotify', 'read_ru_bdirect_overkings_cmd_castles_ResourcePointCaptureResolvedNotify', 'write_ru_bdirect_overkings_cmd_castles_ResourcePointCaptureResolvedNotify'),
    190114829: ('ResourcePointPillageResolvedNotify', 'read_ru_bdirect_overkings_cmd_castles_ResourcePointPillageResolvedNotify', 'write_ru_bdirect_overkings_cmd_castles_ResourcePointPillageResolvedNotify'),
    1845714850: ('ResourcePointPillageStartedNotify', 'read_ru_bdirect_overkings_cmd_castles_ResourcePointPillageStartedNotify', 'write_ru_bdirect_overkings_cmd_castles_ResourcePointPillageStartedNotify'),
    51837883: ('CharDeletedNotify', 'read_ru_bdirect_overkings_cmd_charprofile_CharDeletedNotify', 'write_ru_bdirect_overkings_cmd_charprofile_CharDeletedNotify'),
    135151223: ('CharDeletionCanceledNotify', 'read_ru_bdirect_overkings_cmd_charprofile_CharDeletionCanceledNotify', 'write_ru_bdirect_overkings_cmd_charprofile_CharDeletionCanceledNotify'),
    980961487: ('FirstMonsterKillNotify', 'read_ru_bdirect_overkings_cmd_charprofile_FirstMonsterKillNotify', 'write_ru_bdirect_overkings_cmd_charprofile_FirstMonsterKillNotify'),
    1721425954: ('GenerateNameCommand', 'read_ru_bdirect_overkings_cmd_charprofile_GenerateNameCommand', 'write_ru_bdirect_overkings_cmd_charprofile_GenerateNameCommand'),
    27668279: ('GenerateNameReply', 'read_ru_bdirect_overkings_cmd_charprofile_GenerateNameReply', 'write_ru_bdirect_overkings_cmd_charprofile_GenerateNameReply'),
    1517515855: ('GetBossPointsCommand', 'read_ru_bdirect_overkings_cmd_charprofile_GetBossPointsCommand', 'write_ru_bdirect_overkings_cmd_charprofile_GetBossPointsCommand'),
    1537264973: ('GetBossPointsReply', 'read_ru_bdirect_overkings_cmd_charprofile_GetBossPointsReply', 'write_ru_bdirect_overkings_cmd_charprofile_GetBossPointsReply'),
    1061836021: ('GetCharacterOperationsCommand', 'read_ru_bdirect_overkings_cmd_charprofile_GetCharacterOperationsCommand', 'write_ru_bdirect_overkings_cmd_charprofile_GetCharacterOperationsCommand'),
    1912042966: ('GetCharacterOperationsReply', 'read_ru_bdirect_overkings_cmd_charprofile_GetCharacterOperationsReply', 'write_ru_bdirect_overkings_cmd_charprofile_GetCharacterOperationsReply'),
    2040534686: ('GetDealerBalanceCommand', 'read_ru_bdirect_overkings_cmd_charprofile_GetDealerBalanceCommand', 'write_ru_bdirect_overkings_cmd_charprofile_GetDealerBalanceCommand'),
    1583488451: ('GetDealerBalanceReply', 'read_ru_bdirect_overkings_cmd_charprofile_GetDealerBalanceReply', 'write_ru_bdirect_overkings_cmd_charprofile_GetDealerBalanceReply'),
    949719642: ('GetPublicCharacterInfoCommand', 'read_ru_bdirect_overkings_cmd_charprofile_GetPublicCharacterInfoCommand', 'write_ru_bdirect_overkings_cmd_charprofile_GetPublicCharacterInfoCommand'),
    1881147659: ('GetPublicCharacterInfoReply', 'read_ru_bdirect_overkings_cmd_charprofile_GetPublicCharacterInfoReply', 'write_ru_bdirect_overkings_cmd_charprofile_GetPublicCharacterInfoReply'),
    1213794528: ('GetPvPStatsCommand', 'read_ru_bdirect_overkings_cmd_charprofile_GetPvPStatsCommand', 'write_ru_bdirect_overkings_cmd_charprofile_GetPvPStatsCommand'),
    471219146: ('GetPvPStatsReply', 'read_ru_bdirect_overkings_cmd_charprofile_GetPvPStatsReply', 'write_ru_bdirect_overkings_cmd_charprofile_GetPvPStatsReply'),
    1663940134: ('GetRegisteredCharactersReply', 'read_ru_bdirect_overkings_cmd_charprofile_GetRegisteredCharactersReply', 'write_ru_bdirect_overkings_cmd_charprofile_GetRegisteredCharactersReply'),
    1754024313: ('ProfileGiftReceivedNotify', 'read_ru_bdirect_overkings_cmd_charprofile_ProfileGiftReceivedNotify', 'write_ru_bdirect_overkings_cmd_charprofile_ProfileGiftReceivedNotify'),
    1639751253: ('ReceivedMoneyTransferNotify', 'read_ru_bdirect_overkings_cmd_charprofile_ReceivedMoneyTransferNotify', 'write_ru_bdirect_overkings_cmd_charprofile_ReceivedMoneyTransferNotify'),
    1027671284: ('RegisterCharacterCommand', 'read_ru_bdirect_overkings_cmd_charprofile_RegisterCharacterCommand', 'write_ru_bdirect_overkings_cmd_charprofile_RegisterCharacterCommand'),
    1262388208: ('RegisterCharacterReply', 'read_ru_bdirect_overkings_cmd_charprofile_RegisterCharacterReply', 'write_ru_bdirect_overkings_cmd_charprofile_RegisterCharacterReply'),
    265684102: ('SetAutoConsumeCommand', 'read_ru_bdirect_overkings_cmd_charprofile_SetAutoConsumeCommand', 'write_ru_bdirect_overkings_cmd_charprofile_SetAutoConsumeCommand'),
    324246270: ('SetCostumeCommand', 'read_ru_bdirect_overkings_cmd_charprofile_SetCostumeCommand', 'write_ru_bdirect_overkings_cmd_charprofile_SetCostumeCommand'),
    1141393047: ('StatsChangeNotify', 'read_ru_bdirect_overkings_cmd_charprofile_StatsChangeNotify', 'write_ru_bdirect_overkings_cmd_charprofile_StatsChangeNotify'),
    1159318499: ('TournamentRatingInfo', 'read_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfo', 'write_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfo'),
    575169794: ('TournamentRatingInfos', 'read_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfos', 'write_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfos'),
    1895089565: ('TransferMoneyCommand', 'read_ru_bdirect_overkings_cmd_charprofile_TransferMoneyCommand', 'write_ru_bdirect_overkings_cmd_charprofile_TransferMoneyCommand'),
    1617318678: ('GetTooltipCharacterInfoCommand', 'read_ru_bdirect_overkings_cmd_chars_GetTooltipCharacterInfoCommand', 'write_ru_bdirect_overkings_cmd_chars_GetTooltipCharacterInfoCommand'),
    1110947523: ('GetTooltipCharacterInfoReply', 'read_ru_bdirect_overkings_cmd_chars_GetTooltipCharacterInfoReply', 'write_ru_bdirect_overkings_cmd_chars_GetTooltipCharacterInfoReply'),
    1552533887: ('ClanAwardGainedNotify', 'read_ru_bdirect_overkings_cmd_chars_achieve_ClanAwardGainedNotify', 'write_ru_bdirect_overkings_cmd_chars_achieve_ClanAwardGainedNotify'),
    2029441342: ('ConcurrentAchieveNotify', 'read_ru_bdirect_overkings_cmd_chars_achieve_ConcurrentAchieveNotify', 'write_ru_bdirect_overkings_cmd_chars_achieve_ConcurrentAchieveNotify'),
    846619612: ('EliteAchieveGainedNotify', 'read_ru_bdirect_overkings_cmd_chars_achieve_EliteAchieveGainedNotify', 'write_ru_bdirect_overkings_cmd_chars_achieve_EliteAchieveGainedNotify'),
    219261864: ('ProgressAchieveDroppedNotify', 'read_ru_bdirect_overkings_cmd_chars_achieve_ProgressAchieveDroppedNotify', 'write_ru_bdirect_overkings_cmd_chars_achieve_ProgressAchieveDroppedNotify'),
    1693837734: ('ProgressAchieveNotify', 'read_ru_bdirect_overkings_cmd_chars_achieve_ProgressAchieveNotify', 'write_ru_bdirect_overkings_cmd_chars_achieve_ProgressAchieveNotify'),
    864629089: ('CharDefendLevelChangedNotify', 'read_ru_bdirect_overkings_cmd_chars_events_CharDefendLevelChangedNotify', 'write_ru_bdirect_overkings_cmd_chars_events_CharDefendLevelChangedNotify'),
    1921672234: ('CharEventNotify', 'read_ru_bdirect_overkings_cmd_chars_events_CharEventNotify', 'write_ru_bdirect_overkings_cmd_chars_events_CharEventNotify'),
    704610452: ('CrisisEventNotify', 'read_ru_bdirect_overkings_cmd_chars_events_CrisisEventNotify', 'write_ru_bdirect_overkings_cmd_chars_events_CrisisEventNotify'),
    314557231: ('FollowedCrisisEventCommand', 'read_ru_bdirect_overkings_cmd_chars_events_FollowedCrisisEventCommand', 'write_ru_bdirect_overkings_cmd_chars_events_FollowedCrisisEventCommand'),
    1481087420: ('StopCrisisEventCommand', 'read_ru_bdirect_overkings_cmd_chars_events_StopCrisisEventCommand', 'write_ru_bdirect_overkings_cmd_chars_events_StopCrisisEventCommand'),
    764881824: ('AdminDampNotify', 'read_ru_bdirect_overkings_cmd_chat_AdminDampNotify', 'write_ru_bdirect_overkings_cmd_chat_AdminDampNotify'),
    2057012551: ('BattlefieldChannelEnterNotify', 'read_ru_bdirect_overkings_cmd_chat_BattlefieldChannelEnterNotify', 'write_ru_bdirect_overkings_cmd_chat_BattlefieldChannelEnterNotify'),
    1328337795: ('BattlefieldChannelLeaveNotify', 'read_ru_bdirect_overkings_cmd_chat_BattlefieldChannelLeaveNotify', 'write_ru_bdirect_overkings_cmd_chat_BattlefieldChannelLeaveNotify'),
    1776880372: ('ChannelEnterNotify', 'read_ru_bdirect_overkings_cmd_chat_ChannelEnterNotify', 'write_ru_bdirect_overkings_cmd_chat_ChannelEnterNotify'),
    1549687864: ('ChannelLeaveNotify', 'read_ru_bdirect_overkings_cmd_chat_ChannelLeaveNotify', 'write_ru_bdirect_overkings_cmd_chat_ChannelLeaveNotify'),
    350649966: ('ChannelStateNotify', 'read_ru_bdirect_overkings_cmd_chat_ChannelStateNotify', 'write_ru_bdirect_overkings_cmd_chat_ChannelStateNotify'),
    765231953: ('ChannelUserDampenedNotify', 'read_ru_bdirect_overkings_cmd_chat_ChannelUserDampenedNotify', 'write_ru_bdirect_overkings_cmd_chat_ChannelUserDampenedNotify'),
    594575821: ('ChannelUserNameChangeNotify', 'read_ru_bdirect_overkings_cmd_chat_ChannelUserNameChangeNotify', 'write_ru_bdirect_overkings_cmd_chat_ChannelUserNameChangeNotify'),
    268009747: ('ChannelUserStateChangeNotify', 'read_ru_bdirect_overkings_cmd_chat_ChannelUserStateChangeNotify', 'write_ru_bdirect_overkings_cmd_chat_ChannelUserStateChangeNotify'),
    922273705: ('ChatMessageNotify', 'read_ru_bdirect_overkings_cmd_chat_ChatMessageNotify', 'write_ru_bdirect_overkings_cmd_chat_ChatMessageNotify'),
    325812519: ('OpenExternalPrivateChannelCommand', 'read_ru_bdirect_overkings_cmd_chat_OpenExternalPrivateChannelCommand', 'write_ru_bdirect_overkings_cmd_chat_OpenExternalPrivateChannelCommand'),
    828046897: ('OpenPrivateChannelCommand', 'read_ru_bdirect_overkings_cmd_chat_OpenPrivateChannelCommand', 'write_ru_bdirect_overkings_cmd_chat_OpenPrivateChannelCommand'),
    850588006: ('OpenPrivateChannelReply', 'read_ru_bdirect_overkings_cmd_chat_OpenPrivateChannelReply', 'write_ru_bdirect_overkings_cmd_chat_OpenPrivateChannelReply'),
    1783501932: ('PlayerDampNotify', 'read_ru_bdirect_overkings_cmd_chat_PlayerDampNotify', 'write_ru_bdirect_overkings_cmd_chat_PlayerDampNotify'),
    403120043: ('SendMessageCommand', 'read_ru_bdirect_overkings_cmd_chat_SendMessageCommand', 'write_ru_bdirect_overkings_cmd_chat_SendMessageCommand'),
    1055706087: ('SendMessageReply', 'read_ru_bdirect_overkings_cmd_chat_SendMessageReply', 'write_ru_bdirect_overkings_cmd_chat_SendMessageReply'),
    792261875: ('SubscribeCommand', 'read_ru_bdirect_overkings_cmd_chat_SubscribeCommand', 'write_ru_bdirect_overkings_cmd_chat_SubscribeCommand'),
    1449732073: ('SubscribeReply', 'read_ru_bdirect_overkings_cmd_chat_SubscribeReply', 'write_ru_bdirect_overkings_cmd_chat_SubscribeReply'),
    2086299685: ('SwitchHelpSubChannelCommand', 'read_ru_bdirect_overkings_cmd_chat_SwitchHelpSubChannelCommand', 'write_ru_bdirect_overkings_cmd_chat_SwitchHelpSubChannelCommand'),
    1809983697: ('SwitchSubChannelCommand', 'read_ru_bdirect_overkings_cmd_chat_SwitchSubChannelCommand', 'write_ru_bdirect_overkings_cmd_chat_SwitchSubChannelCommand'),
    1430188550: ('UnsubscribeCommand', 'read_ru_bdirect_overkings_cmd_chat_UnsubscribeCommand', 'write_ru_bdirect_overkings_cmd_chat_UnsubscribeCommand'),
    692897408: ('ClanChangeMemberRoleCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanChangeMemberRoleCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanChangeMemberRoleCommand'),
    1217993764: ('ClanChangeRelationCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanChangeRelationCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanChangeRelationCommand'),
    729209526: ('ClanDonatePlatinumCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanDonatePlatinumCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanDonatePlatinumCommand'),
    271493436: ('ClanEmblemChangeNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanEmblemChangeNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanEmblemChangeNotify'),
    224916464: ('ClanGetNextLevelCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanGetNextLevelCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanGetNextLevelCommand'),
    1244983677: ('ClanGetNextLevelReply', 'read_ru_bdirect_overkings_cmd_clan_ClanGetNextLevelReply', 'write_ru_bdirect_overkings_cmd_clan_ClanGetNextLevelReply'),
    1171767339: ('ClanInvitationCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanInvitationCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanInvitationCommand'),
    1384705887: ('ClanInvitationNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanInvitationNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanInvitationNotify'),
    381445289: ('ClanInvitationResponseCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanInvitationResponseCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanInvitationResponseCommand'),
    1967170131: ('ClanInvitationResponseNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanInvitationResponseNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanInvitationResponseNotify'),
    1763147775: ('ClanKickCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanKickCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanKickCommand'),
    152901044: ('ClanLeaveCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanLeaveCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanLeaveCommand'),
    687308516: ('ClanLevelUpCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanLevelUpCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanLevelUpCommand'),
    1345139380: ('ClanLevelUpNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanLevelUpNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanLevelUpNotify'),
    1385572135: ('ClanMemberJoinedNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanMemberJoinedNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanMemberJoinedNotify'),
    2083746957: ('ClanMemberKickedNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanMemberKickedNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanMemberKickedNotify'),
    2002147120: ('ClanMemberLeftNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanMemberLeftNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanMemberLeftNotify'),
    1230057025: ('ClanMemberNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanMemberNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanMemberNotify'),
    1912913101: ('ClanMemberRoleChangedNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanMemberRoleChangedNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanMemberRoleChangedNotify'),
    1634979332: ('ClanMemberStateNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanMemberStateNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanMemberStateNotify'),
    1379089030: ('ClanModifyRoleCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanModifyRoleCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanModifyRoleCommand'),
    1398227459: ('ClanNameChangedNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanNameChangedNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanNameChangedNotify'),
    702086906: ('ClanRelationsChangedNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanRelationsChangedNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanRelationsChangedNotify'),
    214354480: ('ClanRoleModifiedNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanRoleModifiedNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanRoleModifiedNotify'),
    996255293: ('ClanStatusChangedNotify', 'read_ru_bdirect_overkings_cmd_clan_ClanStatusChangedNotify', 'write_ru_bdirect_overkings_cmd_clan_ClanStatusChangedNotify'),
    1559061090: ('ClanTransferStatusCommand', 'read_ru_bdirect_overkings_cmd_clan_ClanTransferStatusCommand', 'write_ru_bdirect_overkings_cmd_clan_ClanTransferStatusCommand'),
    460026871: ('GetFullClanInfoCommand', 'read_ru_bdirect_overkings_cmd_clan_GetFullClanInfoCommand', 'write_ru_bdirect_overkings_cmd_clan_GetFullClanInfoCommand'),
    805004914: ('GetFullClanInfoReply', 'read_ru_bdirect_overkings_cmd_clan_GetFullClanInfoReply', 'write_ru_bdirect_overkings_cmd_clan_GetFullClanInfoReply'),
    1071886062: ('GetPublicClanInfoCommand', 'read_ru_bdirect_overkings_cmd_clan_GetPublicClanInfoCommand', 'write_ru_bdirect_overkings_cmd_clan_GetPublicClanInfoCommand'),
    926950970: ('GetPublicClanInfoReply', 'read_ru_bdirect_overkings_cmd_clan_GetPublicClanInfoReply', 'write_ru_bdirect_overkings_cmd_clan_GetPublicClanInfoReply'),
    2042839903: ('SetClanTaxesCommand', 'read_ru_bdirect_overkings_cmd_clan_SetClanTaxesCommand', 'write_ru_bdirect_overkings_cmd_clan_SetClanTaxesCommand'),
    1925379458: ('SetPersonalDiamondTaxCommand', 'read_ru_bdirect_overkings_cmd_clan_SetPersonalDiamondTaxCommand', 'write_ru_bdirect_overkings_cmd_clan_SetPersonalDiamondTaxCommand'),
    355026906: ('SkillChangedNotify', 'read_ru_bdirect_overkings_cmd_craft_SkillChangedNotify', 'write_ru_bdirect_overkings_cmd_craft_SkillChangedNotify'),
    1311543855: ('DailyLoginGiftInfoCommand', 'read_ru_bdirect_overkings_cmd_dailylogin_DailyLoginGiftInfoCommand', 'write_ru_bdirect_overkings_cmd_dailylogin_DailyLoginGiftInfoCommand'),
    1064754997: ('DailyLoginGiftInfoReply', 'read_ru_bdirect_overkings_cmd_dailylogin_DailyLoginGiftInfoReply', 'write_ru_bdirect_overkings_cmd_dailylogin_DailyLoginGiftInfoReply'),
    1216902028: ('ReceiveDailyLoginGiftCommand', 'read_ru_bdirect_overkings_cmd_dailylogin_ReceiveDailyLoginGiftCommand', 'write_ru_bdirect_overkings_cmd_dailylogin_ReceiveDailyLoginGiftCommand'),
    1178490878: ('ReceiveDailyLoginGiftReply', 'read_ru_bdirect_overkings_cmd_dailylogin_ReceiveDailyLoginGiftReply', 'write_ru_bdirect_overkings_cmd_dailylogin_ReceiveDailyLoginGiftReply'),
    1429369990: ('DuelInvitationCommand', 'read_ru_bdirect_overkings_cmd_duel_DuelInvitationCommand', 'write_ru_bdirect_overkings_cmd_duel_DuelInvitationCommand'),
    1833310917: ('DuelInvitationNotify', 'read_ru_bdirect_overkings_cmd_duel_DuelInvitationNotify', 'write_ru_bdirect_overkings_cmd_duel_DuelInvitationNotify'),
    1753028727: ('DuelInvitationResponseCommand', 'read_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseCommand', 'write_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseCommand'),
    170569849: ('DuelInvitationResponseNotify', 'read_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseNotify', 'write_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseNotify'),
    398824573: ('DuelInvitationResponseReply', 'read_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseReply', 'write_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseReply'),
    1904924774: ('DuelJoinNotify', 'read_ru_bdirect_overkings_cmd_duel_DuelJoinNotify', 'write_ru_bdirect_overkings_cmd_duel_DuelJoinNotify'),
    802604563: ('CommandErrorReply', 'read_ru_bdirect_overkings_cmd_error_CommandErrorReply', 'write_ru_bdirect_overkings_cmd_error_CommandErrorReply'),
    1616801862: ('StringsArray', 'read_ru_bdirect_overkings_cmd_error_StringsArray', 'write_ru_bdirect_overkings_cmd_error_StringsArray'),
    565723325: ('AbstractUpgradeCastleCommand', 'read_ru_bdirect_overkings_cmd_fort_AbstractUpgradeCastleCommand', 'write_ru_bdirect_overkings_cmd_fort_AbstractUpgradeCastleCommand'),
    1049157271: ('CastleFortStateChangedNotify', 'read_ru_bdirect_overkings_cmd_fort_CastleFortStateChangedNotify', 'write_ru_bdirect_overkings_cmd_fort_CastleFortStateChangedNotify'),
    441768168: ('GetCastleStateCommand', 'read_ru_bdirect_overkings_cmd_fort_GetCastleStateCommand', 'write_ru_bdirect_overkings_cmd_fort_GetCastleStateCommand'),
    80925442: ('GetCastleStateReply', 'read_ru_bdirect_overkings_cmd_fort_GetCastleStateReply', 'write_ru_bdirect_overkings_cmd_fort_GetCastleStateReply'),
    381368607: ('SetGuardEnabledCommand', 'read_ru_bdirect_overkings_cmd_fort_SetGuardEnabledCommand', 'write_ru_bdirect_overkings_cmd_fort_SetGuardEnabledCommand'),
    1079461898: ('UpgradeCastleCommand', 'read_ru_bdirect_overkings_cmd_fort_UpgradeCastleCommand', 'write_ru_bdirect_overkings_cmd_fort_UpgradeCastleCommand'),
    1313514778: ('UpgradeCastleGuardCommand', 'read_ru_bdirect_overkings_cmd_fort_UpgradeCastleGuardCommand', 'write_ru_bdirect_overkings_cmd_fort_UpgradeCastleGuardCommand'),
    2008751640: ('UpgradeResourcePointCommand', 'read_ru_bdirect_overkings_cmd_fort_UpgradeResourcePointCommand', 'write_ru_bdirect_overkings_cmd_fort_UpgradeResourcePointCommand'),
    1475163045: ('UpgradeResourceProductivityCommand', 'read_ru_bdirect_overkings_cmd_fort_UpgradeResourceProductivityCommand', 'write_ru_bdirect_overkings_cmd_fort_UpgradeResourceProductivityCommand'),
    1803508547: ('AbstractGiftCommand', 'read_ru_bdirect_overkings_cmd_gifts_AbstractGiftCommand', 'write_ru_bdirect_overkings_cmd_gifts_AbstractGiftCommand'),
    322513565: ('ReceiveGiftCommand', 'read_ru_bdirect_overkings_cmd_gifts_ReceiveGiftCommand', 'write_ru_bdirect_overkings_cmd_gifts_ReceiveGiftCommand'),
    442390025: ('ViewGiftCommand', 'read_ru_bdirect_overkings_cmd_gifts_ViewGiftCommand', 'write_ru_bdirect_overkings_cmd_gifts_ViewGiftCommand'),
    276850976: ('ViewGiftReply', 'read_ru_bdirect_overkings_cmd_gifts_ViewGiftReply', 'write_ru_bdirect_overkings_cmd_gifts_ViewGiftReply'),
    195832367: ('GroupInvitationCommand', 'read_ru_bdirect_overkings_cmd_group_GroupInvitationCommand', 'write_ru_bdirect_overkings_cmd_group_GroupInvitationCommand'),
    769769405: ('GroupInvitationNotify', 'read_ru_bdirect_overkings_cmd_group_GroupInvitationNotify', 'write_ru_bdirect_overkings_cmd_group_GroupInvitationNotify'),
    1291810782: ('GroupInvitationResponseCommand', 'read_ru_bdirect_overkings_cmd_group_GroupInvitationResponseCommand', 'write_ru_bdirect_overkings_cmd_group_GroupInvitationResponseCommand'),
    1021755276: ('GroupInvitationResponseNotify', 'read_ru_bdirect_overkings_cmd_group_GroupInvitationResponseNotify', 'write_ru_bdirect_overkings_cmd_group_GroupInvitationResponseNotify'),
    1481333412: ('GroupKickCommand', 'read_ru_bdirect_overkings_cmd_group_GroupKickCommand', 'write_ru_bdirect_overkings_cmd_group_GroupKickCommand'),
    1986557288: ('GroupKickNotify', 'read_ru_bdirect_overkings_cmd_group_GroupKickNotify', 'write_ru_bdirect_overkings_cmd_group_GroupKickNotify'),
    1351622391: ('GroupLeaveCommand', 'read_ru_bdirect_overkings_cmd_group_GroupLeaveCommand', 'write_ru_bdirect_overkings_cmd_group_GroupLeaveCommand'),
    2122782843: ('GroupMemberBossDropLockedNotify', 'read_ru_bdirect_overkings_cmd_group_GroupMemberBossDropLockedNotify', 'write_ru_bdirect_overkings_cmd_group_GroupMemberBossDropLockedNotify'),
    1962413091: ('GroupMemberChangedCostumeNotify', 'read_ru_bdirect_overkings_cmd_group_GroupMemberChangedCostumeNotify', 'write_ru_bdirect_overkings_cmd_group_GroupMemberChangedCostumeNotify'),
    1741368253: ('GroupMemberChangedLookNotify', 'read_ru_bdirect_overkings_cmd_group_GroupMemberChangedLookNotify', 'write_ru_bdirect_overkings_cmd_group_GroupMemberChangedLookNotify'),
    1328681420: ('GroupMemberChangedServiceNotify', 'read_ru_bdirect_overkings_cmd_group_GroupMemberChangedServiceNotify', 'write_ru_bdirect_overkings_cmd_group_GroupMemberChangedServiceNotify'),
    1437964502: ('GroupMemberJoinedNotify', 'read_ru_bdirect_overkings_cmd_group_GroupMemberJoinedNotify', 'write_ru_bdirect_overkings_cmd_group_GroupMemberJoinedNotify'),
    138348494: ('GroupMemberLeftNotify', 'read_ru_bdirect_overkings_cmd_group_GroupMemberLeftNotify', 'write_ru_bdirect_overkings_cmd_group_GroupMemberLeftNotify'),
    771644307: ('GroupMemberMovedNotify', 'read_ru_bdirect_overkings_cmd_group_GroupMemberMovedNotify', 'write_ru_bdirect_overkings_cmd_group_GroupMemberMovedNotify'),
    117797664: ('GroupMemberPromotedNotify', 'read_ru_bdirect_overkings_cmd_group_GroupMemberPromotedNotify', 'write_ru_bdirect_overkings_cmd_group_GroupMemberPromotedNotify'),
    789062664: ('GroupMemberStateNotify', 'read_ru_bdirect_overkings_cmd_group_GroupMemberStateNotify', 'write_ru_bdirect_overkings_cmd_group_GroupMemberStateNotify'),
    669718311: ('GroupPromoteCommand', 'read_ru_bdirect_overkings_cmd_group_GroupPromoteCommand', 'write_ru_bdirect_overkings_cmd_group_GroupPromoteCommand'),
    996483705: ('SetInteractionRestrictionCommand', 'read_ru_bdirect_overkings_cmd_interactions_SetInteractionRestrictionCommand', 'write_ru_bdirect_overkings_cmd_interactions_SetInteractionRestrictionCommand'),
    610893717: ('AbstractMoveItemsCommand', 'read_ru_bdirect_overkings_cmd_itemizer_AbstractMoveItemsCommand', 'write_ru_bdirect_overkings_cmd_itemizer_AbstractMoveItemsCommand'),
    1833553134: ('ContainersDiffNotify', 'read_ru_bdirect_overkings_cmd_itemizer_ContainersDiffNotify', 'write_ru_bdirect_overkings_cmd_itemizer_ContainersDiffNotify'),
    1765095564: ('CooldownInfo', 'read_ru_bdirect_overkings_cmd_itemizer_CooldownInfo', 'write_ru_bdirect_overkings_cmd_itemizer_CooldownInfo'),
    888368957: ('CooldownNotify', 'read_ru_bdirect_overkings_cmd_itemizer_CooldownNotify', 'write_ru_bdirect_overkings_cmd_itemizer_CooldownNotify'),
    1191706987: ('DestroyItemCommand', 'read_ru_bdirect_overkings_cmd_itemizer_DestroyItemCommand', 'write_ru_bdirect_overkings_cmd_itemizer_DestroyItemCommand'),
    111988279: ('ElixirActionNotify', 'read_ru_bdirect_overkings_cmd_itemizer_ElixirActionNotify', 'write_ru_bdirect_overkings_cmd_itemizer_ElixirActionNotify'),
    185127741: ('GetBankStateCommand', 'read_ru_bdirect_overkings_cmd_itemizer_GetBankStateCommand', 'write_ru_bdirect_overkings_cmd_itemizer_GetBankStateCommand'),
    1816136444: ('GetBankStateReply', 'read_ru_bdirect_overkings_cmd_itemizer_GetBankStateReply', 'write_ru_bdirect_overkings_cmd_itemizer_GetBankStateReply'),
    1750255266: ('ItemsGainNotify', 'read_ru_bdirect_overkings_cmd_itemizer_ItemsGainNotify', 'write_ru_bdirect_overkings_cmd_itemizer_ItemsGainNotify'),
    776154463: ('MoveItemsCommand', 'read_ru_bdirect_overkings_cmd_itemizer_MoveItemsCommand', 'write_ru_bdirect_overkings_cmd_itemizer_MoveItemsCommand'),
    1291128817: ('MoveItemsFromMailCommand', 'read_ru_bdirect_overkings_cmd_itemizer_MoveItemsFromMailCommand', 'write_ru_bdirect_overkings_cmd_itemizer_MoveItemsFromMailCommand'),
    1155279571: ('PreresolveNotify', 'read_ru_bdirect_overkings_cmd_itemizer_PreresolveNotify', 'write_ru_bdirect_overkings_cmd_itemizer_PreresolveNotify'),
    1793637862: ('ResolveItemCommand', 'read_ru_bdirect_overkings_cmd_itemizer_ResolveItemCommand', 'write_ru_bdirect_overkings_cmd_itemizer_ResolveItemCommand'),
    1031346148: ('ResolveItemPrototypeCommand', 'read_ru_bdirect_overkings_cmd_itemizer_ResolveItemPrototypeCommand', 'write_ru_bdirect_overkings_cmd_itemizer_ResolveItemPrototypeCommand'),
    452451010: ('ResolveItemPrototypeReply', 'read_ru_bdirect_overkings_cmd_itemizer_ResolveItemPrototypeReply', 'write_ru_bdirect_overkings_cmd_itemizer_ResolveItemPrototypeReply'),
    638606542: ('ResolveItemReply', 'read_ru_bdirect_overkings_cmd_itemizer_ResolveItemReply', 'write_ru_bdirect_overkings_cmd_itemizer_ResolveItemReply'),
    428614275: ('ResolveItemSetCommand', 'read_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetCommand', 'write_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetCommand'),
    1511610328: ('ResolveItemSetForGroupCommand', 'read_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetForGroupCommand', 'write_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetForGroupCommand'),
    2008266391: ('ResolveItemSetReply', 'read_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetReply', 'write_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetReply'),
    803458650: ('ResolveResourceImageCommand', 'read_ru_bdirect_overkings_cmd_itemizer_ResolveResourceImageCommand', 'write_ru_bdirect_overkings_cmd_itemizer_ResolveResourceImageCommand'),
    687214141: ('ResolveResourceImageReply', 'read_ru_bdirect_overkings_cmd_itemizer_ResolveResourceImageReply', 'write_ru_bdirect_overkings_cmd_itemizer_ResolveResourceImageReply'),
    1153350986: ('ResourceImageData', 'read_ru_bdirect_overkings_cmd_itemizer_ResourceImageData', 'write_ru_bdirect_overkings_cmd_itemizer_ResourceImageData'),
    2063048180: ('SharpenItemCommand', 'read_ru_bdirect_overkings_cmd_itemizer_SharpenItemCommand', 'write_ru_bdirect_overkings_cmd_itemizer_SharpenItemCommand'),
    1437879849: ('DeleteMessageCommand', 'read_ru_bdirect_overkings_cmd_mail_DeleteMessageCommand', 'write_ru_bdirect_overkings_cmd_mail_DeleteMessageCommand'),
    1158832563: ('GetMailMessagePriceCommand', 'read_ru_bdirect_overkings_cmd_mail_GetMailMessagePriceCommand', 'write_ru_bdirect_overkings_cmd_mail_GetMailMessagePriceCommand'),
    1550352490: ('GetMailMessagePriceReply', 'read_ru_bdirect_overkings_cmd_mail_GetMailMessagePriceReply', 'write_ru_bdirect_overkings_cmd_mail_GetMailMessagePriceReply'),
    1536687354: ('GetMailMessagesCommand', 'read_ru_bdirect_overkings_cmd_mail_GetMailMessagesCommand', 'write_ru_bdirect_overkings_cmd_mail_GetMailMessagesCommand'),
    387404267: ('GetMailMessagesReply', 'read_ru_bdirect_overkings_cmd_mail_GetMailMessagesReply', 'write_ru_bdirect_overkings_cmd_mail_GetMailMessagesReply'),
    452535216: ('GetMoneyFromMailCommand', 'read_ru_bdirect_overkings_cmd_mail_GetMoneyFromMailCommand', 'write_ru_bdirect_overkings_cmd_mail_GetMoneyFromMailCommand'),
    401044733: ('MailMessageExpiredNotify', 'read_ru_bdirect_overkings_cmd_mail_MailMessageExpiredNotify', 'write_ru_bdirect_overkings_cmd_mail_MailMessageExpiredNotify'),
    440055368: ('NewMailMessageNotify', 'read_ru_bdirect_overkings_cmd_mail_NewMailMessageNotify', 'write_ru_bdirect_overkings_cmd_mail_NewMailMessageNotify'),
    1648937229: ('ReadMessageCommand', 'read_ru_bdirect_overkings_cmd_mail_ReadMessageCommand', 'write_ru_bdirect_overkings_cmd_mail_ReadMessageCommand'),
    583999403: ('ReadMessageReply', 'read_ru_bdirect_overkings_cmd_mail_ReadMessageReply', 'write_ru_bdirect_overkings_cmd_mail_ReadMessageReply'),
    1835069909: ('ReturnMailMessageCommand', 'read_ru_bdirect_overkings_cmd_mail_ReturnMailMessageCommand', 'write_ru_bdirect_overkings_cmd_mail_ReturnMailMessageCommand'),
    2006683359: ('SendMailMessageCommand', 'read_ru_bdirect_overkings_cmd_mail_SendMailMessageCommand', 'write_ru_bdirect_overkings_cmd_mail_SendMailMessageCommand'),
    31954521: ('SendMailMessageReply', 'read_ru_bdirect_overkings_cmd_mail_SendMailMessageReply', 'write_ru_bdirect_overkings_cmd_mail_SendMailMessageReply'),
    1782573961: ('BuyPremiumAccountCommand', 'read_ru_bdirect_overkings_cmd_platinum_BuyPremiumAccountCommand', 'write_ru_bdirect_overkings_cmd_platinum_BuyPremiumAccountCommand'),
    286779691: ('ConvertPlatinumCommand', 'read_ru_bdirect_overkings_cmd_platinum_ConvertPlatinumCommand', 'write_ru_bdirect_overkings_cmd_platinum_ConvertPlatinumCommand'),
    489403395: ('GetCopperByPlatinumCommand', 'read_ru_bdirect_overkings_cmd_platinum_GetCopperByPlatinumCommand', 'write_ru_bdirect_overkings_cmd_platinum_GetCopperByPlatinumCommand'),
    466192217: ('GetCopperByPlatinumReply', 'read_ru_bdirect_overkings_cmd_platinum_GetCopperByPlatinumReply', 'write_ru_bdirect_overkings_cmd_platinum_GetCopperByPlatinumReply'),
    1965600201: ('GetPlatinumByCopperCommand', 'read_ru_bdirect_overkings_cmd_platinum_GetPlatinumByCopperCommand', 'write_ru_bdirect_overkings_cmd_platinum_GetPlatinumByCopperCommand'),
    174428342: ('GetPlatinumByCopperReply', 'read_ru_bdirect_overkings_cmd_platinum_GetPlatinumByCopperReply', 'write_ru_bdirect_overkings_cmd_platinum_GetPlatinumByCopperReply'),
    955636398: ('GetPlatinumStateCommand', 'read_ru_bdirect_overkings_cmd_platinum_GetPlatinumStateCommand', 'write_ru_bdirect_overkings_cmd_platinum_GetPlatinumStateCommand'),
    1875515849: ('PlatinumAddedNotify', 'read_ru_bdirect_overkings_cmd_platinum_PlatinumAddedNotify', 'write_ru_bdirect_overkings_cmd_platinum_PlatinumAddedNotify'),
    1480489596: ('PlatinumOnNextPayNotify', 'read_ru_bdirect_overkings_cmd_platinum_PlatinumOnNextPayNotify', 'write_ru_bdirect_overkings_cmd_platinum_PlatinumOnNextPayNotify'),
    994636270: ('PlatinumOperationReply', 'read_ru_bdirect_overkings_cmd_platinum_PlatinumOperationReply', 'write_ru_bdirect_overkings_cmd_platinum_PlatinumOperationReply'),
    2058237411: ('PlatinumStateReply', 'read_ru_bdirect_overkings_cmd_platinum_PlatinumStateReply', 'write_ru_bdirect_overkings_cmd_platinum_PlatinumStateReply'),
    1976679319: ('PremiumAccountTimeChangedNotify', 'read_ru_bdirect_overkings_cmd_platinum_PremiumAccountTimeChangedNotify', 'write_ru_bdirect_overkings_cmd_platinum_PremiumAccountTimeChangedNotify'),
    856921489: ('ProposalOperationCommand', 'read_ru_bdirect_overkings_cmd_proposals_ProposalOperationCommand', 'write_ru_bdirect_overkings_cmd_proposals_ProposalOperationCommand'),
    1301610216: ('ProposalResponseCommand', 'read_ru_bdirect_overkings_cmd_proposals_ProposalResponseCommand', 'write_ru_bdirect_overkings_cmd_proposals_ProposalResponseCommand'),
    1588891122: ('ProposalSentReply', 'read_ru_bdirect_overkings_cmd_proposals_ProposalSentReply', 'write_ru_bdirect_overkings_cmd_proposals_ProposalSentReply'),
    1237334239: ('WithdrawProposalCommand', 'read_ru_bdirect_overkings_cmd_proposals_WithdrawProposalCommand', 'write_ru_bdirect_overkings_cmd_proposals_WithdrawProposalCommand'),
    67022157: ('WithdrawProposalNotify', 'read_ru_bdirect_overkings_cmd_proposals_WithdrawProposalNotify', 'write_ru_bdirect_overkings_cmd_proposals_WithdrawProposalNotify'),
    1560169845: ('AbstractAttackCommand', 'read_ru_bdirect_overkings_cmd_pvp_AbstractAttackCommand', 'write_ru_bdirect_overkings_cmd_pvp_AbstractAttackCommand'),
    935267388: ('ActiveServiceChangedNotify', 'read_ru_bdirect_overkings_cmd_pvp_ActiveServiceChangedNotify', 'write_ru_bdirect_overkings_cmd_pvp_ActiveServiceChangedNotify'),
    1254194558: ('AmbushCanceledNotify', 'read_ru_bdirect_overkings_cmd_pvp_AmbushCanceledNotify', 'write_ru_bdirect_overkings_cmd_pvp_AmbushCanceledNotify'),
    2107844049: ('AmbushCommand', 'read_ru_bdirect_overkings_cmd_pvp_AmbushCommand', 'write_ru_bdirect_overkings_cmd_pvp_AmbushCommand'),
    1425778672: ('AmbushFailedNotify', 'read_ru_bdirect_overkings_cmd_pvp_AmbushFailedNotify', 'write_ru_bdirect_overkings_cmd_pvp_AmbushFailedNotify'),
    1106128814: ('AmbushMangerNotify', 'read_ru_bdirect_overkings_cmd_pvp_AmbushMangerNotify', 'write_ru_bdirect_overkings_cmd_pvp_AmbushMangerNotify'),
    1503946700: ('AttackCommand', 'read_ru_bdirect_overkings_cmd_pvp_AttackCommand', 'write_ru_bdirect_overkings_cmd_pvp_AttackCommand'),
    1296985104: ('AttackNotify', 'read_ru_bdirect_overkings_cmd_pvp_AttackNotify', 'write_ru_bdirect_overkings_cmd_pvp_AttackNotify'),
    25187583: ('AttackOfferLimitNotify', 'read_ru_bdirect_overkings_cmd_pvp_AttackOfferLimitNotify', 'write_ru_bdirect_overkings_cmd_pvp_AttackOfferLimitNotify'),
    215509204: ('AttackOfferNotify', 'read_ru_bdirect_overkings_cmd_pvp_AttackOfferNotify', 'write_ru_bdirect_overkings_cmd_pvp_AttackOfferNotify'),
    1110799859: ('AttackableCharactersChangesNotify', 'read_ru_bdirect_overkings_cmd_pvp_AttackableCharactersChangesNotify', 'write_ru_bdirect_overkings_cmd_pvp_AttackableCharactersChangesNotify'),
    1711530371: ('CancelAmbushCommand', 'read_ru_bdirect_overkings_cmd_pvp_CancelAmbushCommand', 'write_ru_bdirect_overkings_cmd_pvp_CancelAmbushCommand'),
    428817763: ('CancelAttackOfferCommand', 'read_ru_bdirect_overkings_cmd_pvp_CancelAttackOfferCommand', 'write_ru_bdirect_overkings_cmd_pvp_CancelAttackOfferCommand'),
    1982384535: ('IntendAmbushCommand', 'read_ru_bdirect_overkings_cmd_pvp_IntendAmbushCommand', 'write_ru_bdirect_overkings_cmd_pvp_IntendAmbushCommand'),
    1879552539: ('IntendAmbushReply', 'read_ru_bdirect_overkings_cmd_pvp_IntendAmbushReply', 'write_ru_bdirect_overkings_cmd_pvp_IntendAmbushReply'),
    1378847628: ('IntendAttackCommand', 'read_ru_bdirect_overkings_cmd_pvp_IntendAttackCommand', 'write_ru_bdirect_overkings_cmd_pvp_IntendAttackCommand'),
    1843262067: ('IntendAttackReply', 'read_ru_bdirect_overkings_cmd_pvp_IntendAttackReply', 'write_ru_bdirect_overkings_cmd_pvp_IntendAttackReply'),
    515896654: ('PullOutCommand', 'read_ru_bdirect_overkings_cmd_pvp_PullOutCommand', 'write_ru_bdirect_overkings_cmd_pvp_PullOutCommand'),
    706877721: ('RatingDecreaseStartedNotify', 'read_ru_bdirect_overkings_cmd_pvp_RatingDecreaseStartedNotify', 'write_ru_bdirect_overkings_cmd_pvp_RatingDecreaseStartedNotify'),
    852163919: ('RatingRenewedNotify', 'read_ru_bdirect_overkings_cmd_pvp_RatingRenewedNotify', 'write_ru_bdirect_overkings_cmd_pvp_RatingRenewedNotify'),
    1177674157: ('RemoveOfferNotify', 'read_ru_bdirect_overkings_cmd_pvp_RemoveOfferNotify', 'write_ru_bdirect_overkings_cmd_pvp_RemoveOfferNotify'),
    515423102: ('TargetedOfferNotify', 'read_ru_bdirect_overkings_cmd_pvp_TargetedOfferNotify', 'write_ru_bdirect_overkings_cmd_pvp_TargetedOfferNotify'),
    263110931: ('AbandonQuestCommand', 'read_ru_bdirect_overkings_cmd_quests_AbandonQuestCommand', 'write_ru_bdirect_overkings_cmd_quests_AbandonQuestCommand'),
    143776876: ('AcceptQuestCommand', 'read_ru_bdirect_overkings_cmd_quests_AcceptQuestCommand', 'write_ru_bdirect_overkings_cmd_quests_AcceptQuestCommand'),
    1580671615: ('GetInProgressQuestsCommand', 'read_ru_bdirect_overkings_cmd_quests_GetInProgressQuestsCommand', 'write_ru_bdirect_overkings_cmd_quests_GetInProgressQuestsCommand'),
    629240604: ('GetNPCQuestsListCommand', 'read_ru_bdirect_overkings_cmd_quests_GetNPCQuestsListCommand', 'write_ru_bdirect_overkings_cmd_quests_GetNPCQuestsListCommand'),
    2031298124: ('QuestsListReply', 'read_ru_bdirect_overkings_cmd_quests_QuestsListReply', 'write_ru_bdirect_overkings_cmd_quests_QuestsListReply'),
    1875819807: ('TurnInQuestCommand', 'read_ru_bdirect_overkings_cmd_quests_TurnInQuestCommand', 'write_ru_bdirect_overkings_cmd_quests_TurnInQuestCommand'),
    448900556: ('QuickPanelChangedNotify', 'read_ru_bdirect_overkings_cmd_quickpanel_QuickPanelChangedNotify', 'write_ru_bdirect_overkings_cmd_quickpanel_QuickPanelChangedNotify'),
    1116700041: ('SetAutoAbilityIndexCommand', 'read_ru_bdirect_overkings_cmd_quickpanel_SetAutoAbilityIndexCommand', 'write_ru_bdirect_overkings_cmd_quickpanel_SetAutoAbilityIndexCommand'),
    1250776055: ('SetBottlesAutoUseCommand', 'read_ru_bdirect_overkings_cmd_quickpanel_SetBottlesAutoUseCommand', 'write_ru_bdirect_overkings_cmd_quickpanel_SetBottlesAutoUseCommand'),
    149030680: ('SetBottlesAutoUseNotify', 'read_ru_bdirect_overkings_cmd_quickpanel_SetBottlesAutoUseNotify', 'write_ru_bdirect_overkings_cmd_quickpanel_SetBottlesAutoUseNotify'),
    1988219864: ('SetQuickPanelCommand', 'read_ru_bdirect_overkings_cmd_quickpanel_SetQuickPanelCommand', 'write_ru_bdirect_overkings_cmd_quickpanel_SetQuickPanelCommand'),
    2121842506: ('AchieveRatingsQueryReply', 'read_ru_bdirect_overkings_cmd_ratings_AchieveRatingsQueryReply', 'write_ru_bdirect_overkings_cmd_ratings_AchieveRatingsQueryReply'),
    1965035640: ('ArenaRatingsQueryReply', 'read_ru_bdirect_overkings_cmd_ratings_ArenaRatingsQueryReply', 'write_ru_bdirect_overkings_cmd_ratings_ArenaRatingsQueryReply'),
    1966307269: ('CharacterPvPRatingsQueryReply', 'read_ru_bdirect_overkings_cmd_ratings_CharacterPvPRatingsQueryReply', 'write_ru_bdirect_overkings_cmd_ratings_CharacterPvPRatingsQueryReply'),
    1923994255: ('ClanAchieveRatingsQueryReply', 'read_ru_bdirect_overkings_cmd_ratings_ClanAchieveRatingsQueryReply', 'write_ru_bdirect_overkings_cmd_ratings_ClanAchieveRatingsQueryReply'),
    2062111051: ('RatingsQueryCommand', 'read_ru_bdirect_overkings_cmd_ratings_RatingsQueryCommand', 'write_ru_bdirect_overkings_cmd_ratings_RatingsQueryCommand'),
    1859023500: ('RatingsQueryReply', 'read_ru_bdirect_overkings_cmd_ratings_RatingsQueryReply', 'write_ru_bdirect_overkings_cmd_ratings_RatingsQueryReply'),
    1671032201: ('TournamentRatingQueryReply', 'read_ru_bdirect_overkings_cmd_ratings_TournamentRatingQueryReply', 'write_ru_bdirect_overkings_cmd_ratings_TournamentRatingQueryReply'),
    929613919: ('AddRelationCommand', 'read_ru_bdirect_overkings_cmd_relations_AddRelationCommand', 'write_ru_bdirect_overkings_cmd_relations_AddRelationCommand'),
    824061420: ('RelatedCharacterDeletedNotify', 'read_ru_bdirect_overkings_cmd_relations_RelatedCharacterDeletedNotify', 'write_ru_bdirect_overkings_cmd_relations_RelatedCharacterDeletedNotify'),
    126782422: ('RelatedCharacterInfoChangedNotify', 'read_ru_bdirect_overkings_cmd_relations_RelatedCharacterInfoChangedNotify', 'write_ru_bdirect_overkings_cmd_relations_RelatedCharacterInfoChangedNotify'),
    2135332433: ('RelatedCharacterWentOfflineNotify', 'read_ru_bdirect_overkings_cmd_relations_RelatedCharacterWentOfflineNotify', 'write_ru_bdirect_overkings_cmd_relations_RelatedCharacterWentOfflineNotify'),
    1703935850: ('RemoveRelationCommand', 'read_ru_bdirect_overkings_cmd_relations_RemoveRelationCommand', 'write_ru_bdirect_overkings_cmd_relations_RemoveRelationCommand'),
    934023571: ('ClientTopNotify', 'read_ru_bdirect_overkings_cmd_services_ClientTopNotify', 'write_ru_bdirect_overkings_cmd_services_ClientTopNotify'),
    825049789: ('AbstractBuyCommand', 'read_ru_bdirect_overkings_cmd_shop_AbstractBuyCommand', 'write_ru_bdirect_overkings_cmd_shop_AbstractBuyCommand'),
    1997882811: ('BuyItemCommand', 'read_ru_bdirect_overkings_cmd_shop_BuyItemCommand', 'write_ru_bdirect_overkings_cmd_shop_BuyItemCommand'),
    490993722: ('BuyItemGlobalCommand', 'read_ru_bdirect_overkings_cmd_shop_BuyItemGlobalCommand', 'write_ru_bdirect_overkings_cmd_shop_BuyItemGlobalCommand'),
    790439746: ('BuybackItemCommand', 'read_ru_bdirect_overkings_cmd_shop_BuybackItemCommand', 'write_ru_bdirect_overkings_cmd_shop_BuybackItemCommand'),
    1880431307: ('BuybackItemReply', 'read_ru_bdirect_overkings_cmd_shop_BuybackItemReply', 'write_ru_bdirect_overkings_cmd_shop_BuybackItemReply'),
    102712655: ('GetRepairAllPriceCommand', 'read_ru_bdirect_overkings_cmd_shop_GetRepairAllPriceCommand', 'write_ru_bdirect_overkings_cmd_shop_GetRepairAllPriceCommand'),
    328775433: ('GetRepairPriceCommand', 'read_ru_bdirect_overkings_cmd_shop_GetRepairPriceCommand', 'write_ru_bdirect_overkings_cmd_shop_GetRepairPriceCommand'),
    1296201611: ('GetRepairPriceReply', 'read_ru_bdirect_overkings_cmd_shop_GetRepairPriceReply', 'write_ru_bdirect_overkings_cmd_shop_GetRepairPriceReply'),
    931866730: ('GetShopStateCommand', 'read_ru_bdirect_overkings_cmd_shop_GetShopStateCommand', 'write_ru_bdirect_overkings_cmd_shop_GetShopStateCommand'),
    984728048: ('GetShopStateGlobalCommand', 'read_ru_bdirect_overkings_cmd_shop_GetShopStateGlobalCommand', 'write_ru_bdirect_overkings_cmd_shop_GetShopStateGlobalCommand'),
    1739839371: ('GetShopStateGlobalReply', 'read_ru_bdirect_overkings_cmd_shop_GetShopStateGlobalReply', 'write_ru_bdirect_overkings_cmd_shop_GetShopStateGlobalReply'),
    1933674241: ('GetShopStateReply', 'read_ru_bdirect_overkings_cmd_shop_GetShopStateReply', 'write_ru_bdirect_overkings_cmd_shop_GetShopStateReply'),
    599042557: ('RepairAllCommand', 'read_ru_bdirect_overkings_cmd_shop_RepairAllCommand', 'write_ru_bdirect_overkings_cmd_shop_RepairAllCommand'),
    1562861488: ('RepairCommand', 'read_ru_bdirect_overkings_cmd_shop_RepairCommand', 'write_ru_bdirect_overkings_cmd_shop_RepairCommand'),
    1368127266: ('SellItemCommand', 'read_ru_bdirect_overkings_cmd_shop_SellItemCommand', 'write_ru_bdirect_overkings_cmd_shop_SellItemCommand'),
    561398340: ('SellItemReply', 'read_ru_bdirect_overkings_cmd_shop_SellItemReply', 'write_ru_bdirect_overkings_cmd_shop_SellItemReply'),
    1969739616: ('AttachCharacterToSocialCommand', 'read_ru_bdirect_overkings_cmd_social_AttachCharacterToSocialCommand', 'write_ru_bdirect_overkings_cmd_social_AttachCharacterToSocialCommand'),
    561340474: ('DetachCharacterFromSocialCommand', 'read_ru_bdirect_overkings_cmd_social_DetachCharacterFromSocialCommand', 'write_ru_bdirect_overkings_cmd_social_DetachCharacterFromSocialCommand'),
    2098029293: ('LinkAccountToSocialCommand', 'read_ru_bdirect_overkings_cmd_social_LinkAccountToSocialCommand', 'write_ru_bdirect_overkings_cmd_social_LinkAccountToSocialCommand'),
    1169187843: ('AbstractStatsCommand', 'read_ru_bdirect_overkings_cmd_stats_AbstractStatsCommand', 'write_ru_bdirect_overkings_cmd_stats_AbstractStatsCommand'),
    933904790: ('ConfirmStatsDownloadCommand', 'read_ru_bdirect_overkings_cmd_stats_ConfirmStatsDownloadCommand', 'write_ru_bdirect_overkings_cmd_stats_ConfirmStatsDownloadCommand'),
    1370934731: ('ConfirmStatsDownloadReply', 'read_ru_bdirect_overkings_cmd_stats_ConfirmStatsDownloadReply', 'write_ru_bdirect_overkings_cmd_stats_ConfirmStatsDownloadReply'),
    808993946: ('GetStatsAuthTokenCommand', 'read_ru_bdirect_overkings_cmd_stats_GetStatsAuthTokenCommand', 'write_ru_bdirect_overkings_cmd_stats_GetStatsAuthTokenCommand'),
    1614169836: ('GetStatsAuthTokenReply', 'read_ru_bdirect_overkings_cmd_stats_GetStatsAuthTokenReply', 'write_ru_bdirect_overkings_cmd_stats_GetStatsAuthTokenReply'),
    206633710: ('GetStatsEntriesCommand', 'read_ru_bdirect_overkings_cmd_stats_GetStatsEntriesCommand', 'write_ru_bdirect_overkings_cmd_stats_GetStatsEntriesCommand'),
    874706132: ('GetStatsEntriesReply', 'read_ru_bdirect_overkings_cmd_stats_GetStatsEntriesReply', 'write_ru_bdirect_overkings_cmd_stats_GetStatsEntriesReply'),
    615562965: ('GetStatusAuctionStateCommand', 'read_ru_bdirect_overkings_cmd_statusauction_GetStatusAuctionStateCommand', 'write_ru_bdirect_overkings_cmd_statusauction_GetStatusAuctionStateCommand'),
    1895684123: ('GetStatusAuctionStateReply', 'read_ru_bdirect_overkings_cmd_statusauction_GetStatusAuctionStateReply', 'write_ru_bdirect_overkings_cmd_statusauction_GetStatusAuctionStateReply'),
    1746594043: ('StatusAuctionBidCommand', 'read_ru_bdirect_overkings_cmd_statusauction_StatusAuctionBidCommand', 'write_ru_bdirect_overkings_cmd_statusauction_StatusAuctionBidCommand'),
    1608833088: ('StatusAuctionStateChangedNotify', 'read_ru_bdirect_overkings_cmd_statusauction_StatusAuctionStateChangedNotify', 'write_ru_bdirect_overkings_cmd_statusauction_StatusAuctionStateChangedNotify'),
    1916198740: ('AbstractSaveConfigCommand', 'read_ru_bdirect_overkings_cmd_system_AbstractSaveConfigCommand', 'write_ru_bdirect_overkings_cmd_system_AbstractSaveConfigCommand'),
    17457104: ('CaptchaCommand', 'read_ru_bdirect_overkings_cmd_system_CaptchaCommand', 'write_ru_bdirect_overkings_cmd_system_CaptchaCommand'),
    2051491346: ('ClientExceptionCommand', 'read_ru_bdirect_overkings_cmd_system_ClientExceptionCommand', 'write_ru_bdirect_overkings_cmd_system_ClientExceptionCommand'),
    298966704: ('EnterServiceCommand', 'read_ru_bdirect_overkings_cmd_system_EnterServiceCommand', 'write_ru_bdirect_overkings_cmd_system_EnterServiceCommand'),
    55710330: ('EnterServiceReply', 'read_ru_bdirect_overkings_cmd_system_EnterServiceReply', 'write_ru_bdirect_overkings_cmd_system_EnterServiceReply'),
    653464615: ('JoinPvPCommand', 'read_ru_bdirect_overkings_cmd_system_JoinPvPCommand', 'write_ru_bdirect_overkings_cmd_system_JoinPvPCommand'),
    1053401141: ('LeaveServiceCommand', 'read_ru_bdirect_overkings_cmd_system_LeaveServiceCommand', 'write_ru_bdirect_overkings_cmd_system_LeaveServiceCommand'),
    1657767228: ('LoadConfigReply', 'read_ru_bdirect_overkings_cmd_system_LoadConfigReply', 'write_ru_bdirect_overkings_cmd_system_LoadConfigReply'),
    1398669318: ('PingCommand', 'read_ru_bdirect_overkings_cmd_system_PingCommand', 'write_ru_bdirect_overkings_cmd_system_PingCommand'),
    1171248470: ('SaveAccountConfigCommand', 'read_ru_bdirect_overkings_cmd_system_SaveAccountConfigCommand', 'write_ru_bdirect_overkings_cmd_system_SaveAccountConfigCommand'),
    1308214960: ('SaveCharConfigCommand', 'read_ru_bdirect_overkings_cmd_system_SaveCharConfigCommand', 'write_ru_bdirect_overkings_cmd_system_SaveCharConfigCommand'),
    267537695: ('SaveConnectionInfoCommand', 'read_ru_bdirect_overkings_cmd_system_SaveConnectionInfoCommand', 'write_ru_bdirect_overkings_cmd_system_SaveConnectionInfoCommand'),
    1254467413: ('ServiceDisconnectNotify', 'read_ru_bdirect_overkings_cmd_system_ServiceDisconnectNotify', 'write_ru_bdirect_overkings_cmd_system_ServiceDisconnectNotify'),
    731897195: ('ShutdownNotify', 'read_ru_bdirect_overkings_cmd_system_ShutdownNotify', 'write_ru_bdirect_overkings_cmd_system_ShutdownNotify'),
    2025575549: ('GetOwnTournamentTeamCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetOwnTournamentTeamCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetOwnTournamentTeamCommand'),
    923238383: ('GetTournamentInfoCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentInfoCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentInfoCommand'),
    1839720911: ('GetTournamentInfoReply', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentInfoReply', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentInfoReply'),
    56445964: ('GetTournamentNameCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentNameCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentNameCommand'),
    1937432886: ('GetTournamentNameReply', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentNameReply', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentNameReply'),
    1872374828: ('GetTournamentRatingCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingCommand'),
    408281592: ('GetTournamentRatingReply', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingReply', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingReply'),
    1653508163: ('GetTournamentRatingsCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingsCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingsCommand'),
    1868082577: ('GetTournamentRatingsReply', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingsReply', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingsReply'),
    673130007: ('GetTournamentRemindersCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentRemindersCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentRemindersCommand'),
    1624153459: ('GetTournamentRemindersReply', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentRemindersReply', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentRemindersReply'),
    1027964061: ('GetTournamentRoundCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentRoundCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentRoundCommand'),
    394815882: ('GetTournamentRoundReply', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentRoundReply', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentRoundReply'),
    1933482144: ('GetTournamentTeamCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamCommand'),
    1365353630: ('GetTournamentTeamsCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamsCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamsCommand'),
    1483899968: ('GetTournamentTeamsReply', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamsReply', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamsReply'),
    1123420233: ('GetTournamentsListCommand', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentsListCommand', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentsListCommand'),
    580936945: ('GetTournamentsListReply', 'read_ru_bdirect_overkings_cmd_tournament_GetTournamentsListReply', 'write_ru_bdirect_overkings_cmd_tournament_GetTournamentsListReply'),
    1937098455: ('LeaveTournamentCommand', 'read_ru_bdirect_overkings_cmd_tournament_LeaveTournamentCommand', 'write_ru_bdirect_overkings_cmd_tournament_LeaveTournamentCommand'),
    195352417: ('TournamentTeamReply', 'read_ru_bdirect_overkings_cmd_tournament_TournamentTeamReply', 'write_ru_bdirect_overkings_cmd_tournament_TournamentTeamReply'),
    1876939837: ('CancelTradeCommand', 'read_ru_bdirect_overkings_cmd_trade_CancelTradeCommand', 'write_ru_bdirect_overkings_cmd_trade_CancelTradeCommand'),
    987569283: ('CancelTradeNotify', 'read_ru_bdirect_overkings_cmd_trade_CancelTradeNotify', 'write_ru_bdirect_overkings_cmd_trade_CancelTradeNotify'),
    2043059479: ('CommitTradeOfferCommand', 'read_ru_bdirect_overkings_cmd_trade_CommitTradeOfferCommand', 'write_ru_bdirect_overkings_cmd_trade_CommitTradeOfferCommand'),
    1331393372: ('CommitTradeOfferNotify', 'read_ru_bdirect_overkings_cmd_trade_CommitTradeOfferNotify', 'write_ru_bdirect_overkings_cmd_trade_CommitTradeOfferNotify'),
    1238321801: ('CommitTradeOfferReply', 'read_ru_bdirect_overkings_cmd_trade_CommitTradeOfferReply', 'write_ru_bdirect_overkings_cmd_trade_CommitTradeOfferReply'),
    271113492: ('PrepareTradeOfferCommand', 'read_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferCommand', 'write_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferCommand'),
    1478914353: ('PrepareTradeOfferNotify', 'read_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferNotify', 'write_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferNotify'),
    1944513232: ('PrepareTradeOfferReply', 'read_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferReply', 'write_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferReply'),
    1359773924: ('TradeInviteCommand', 'read_ru_bdirect_overkings_cmd_trade_TradeInviteCommand', 'write_ru_bdirect_overkings_cmd_trade_TradeInviteCommand'),
    2003539645: ('TradeInviteNotify', 'read_ru_bdirect_overkings_cmd_trade_TradeInviteNotify', 'write_ru_bdirect_overkings_cmd_trade_TradeInviteNotify'),
    624455580: ('TradeInviteResponseCommand', 'read_ru_bdirect_overkings_cmd_trade_TradeInviteResponseCommand', 'write_ru_bdirect_overkings_cmd_trade_TradeInviteResponseCommand'),
    46398695: ('TradeInviteResponseNotify', 'read_ru_bdirect_overkings_cmd_trade_TradeInviteResponseNotify', 'write_ru_bdirect_overkings_cmd_trade_TradeInviteResponseNotify'),
    899035753: ('TradePropositionsUpdatedNotify', 'read_ru_bdirect_overkings_cmd_trade_TradePropositionsUpdatedNotify', 'write_ru_bdirect_overkings_cmd_trade_TradePropositionsUpdatedNotify'),
    1821756911: ('UpdateTradeOfferCommand', 'read_ru_bdirect_overkings_cmd_trade_UpdateTradeOfferCommand', 'write_ru_bdirect_overkings_cmd_trade_UpdateTradeOfferCommand'),
    259025997: ('ActivateDifficultyLevelCommand', 'read_ru_bdirect_overkings_cmd_useitem_ActivateDifficultyLevelCommand', 'write_ru_bdirect_overkings_cmd_useitem_ActivateDifficultyLevelCommand'),
    60430823: ('ActivatePremiumAccountCommand', 'read_ru_bdirect_overkings_cmd_useitem_ActivatePremiumAccountCommand', 'write_ru_bdirect_overkings_cmd_useitem_ActivatePremiumAccountCommand'),
    388344439: ('AddBonusCommand', 'read_ru_bdirect_overkings_cmd_useitem_AddBonusCommand', 'write_ru_bdirect_overkings_cmd_useitem_AddBonusCommand'),
    279466069: ('AddBonusCommandSuccessReply', 'read_ru_bdirect_overkings_cmd_useitem_AddBonusCommandSuccessReply', 'write_ru_bdirect_overkings_cmd_useitem_AddBonusCommandSuccessReply'),
    61398163: ('AddToItemSetCommand', 'read_ru_bdirect_overkings_cmd_useitem_AddToItemSetCommand', 'write_ru_bdirect_overkings_cmd_useitem_AddToItemSetCommand'),
    1445096848: ('ApplyClanEmblemCommand', 'read_ru_bdirect_overkings_cmd_useitem_ApplyClanEmblemCommand', 'write_ru_bdirect_overkings_cmd_useitem_ApplyClanEmblemCommand'),
    1535683047: ('AvoidPvPQuotaCommand', 'read_ru_bdirect_overkings_cmd_useitem_AvoidPvPQuotaCommand', 'write_ru_bdirect_overkings_cmd_useitem_AvoidPvPQuotaCommand'),
    396277027: ('CancelDeleteCharacterCommand', 'read_ru_bdirect_overkings_cmd_useitem_CancelDeleteCharacterCommand', 'write_ru_bdirect_overkings_cmd_useitem_CancelDeleteCharacterCommand'),
    739664478: ('CharmItemCommand', 'read_ru_bdirect_overkings_cmd_useitem_CharmItemCommand', 'write_ru_bdirect_overkings_cmd_useitem_CharmItemCommand'),
    1804799608: ('ClanCreationCheckCommand', 'read_ru_bdirect_overkings_cmd_useitem_ClanCreationCheckCommand', 'write_ru_bdirect_overkings_cmd_useitem_ClanCreationCheckCommand'),
    4097262: ('ClanCreationCommand', 'read_ru_bdirect_overkings_cmd_useitem_ClanCreationCommand', 'write_ru_bdirect_overkings_cmd_useitem_ClanCreationCommand'),
    1002207707: ('DefendLevelNullifyCommand', 'read_ru_bdirect_overkings_cmd_useitem_DefendLevelNullifyCommand', 'write_ru_bdirect_overkings_cmd_useitem_DefendLevelNullifyCommand'),
    625186080: ('DeleteCharacterCommand', 'read_ru_bdirect_overkings_cmd_useitem_DeleteCharacterCommand', 'write_ru_bdirect_overkings_cmd_useitem_DeleteCharacterCommand'),
    1298818381: ('DeleteCharacterReply', 'read_ru_bdirect_overkings_cmd_useitem_DeleteCharacterReply', 'write_ru_bdirect_overkings_cmd_useitem_DeleteCharacterReply'),
    1953999257: ('DowngradeItemSetCommand', 'read_ru_bdirect_overkings_cmd_useitem_DowngradeItemSetCommand', 'write_ru_bdirect_overkings_cmd_useitem_DowngradeItemSetCommand'),
    1465622352: ('DrinkPotionByPrototypeCommand', 'read_ru_bdirect_overkings_cmd_useitem_DrinkPotionByPrototypeCommand', 'write_ru_bdirect_overkings_cmd_useitem_DrinkPotionByPrototypeCommand'),
    1161212053: ('DrinkPotionCommand', 'read_ru_bdirect_overkings_cmd_useitem_DrinkPotionCommand', 'write_ru_bdirect_overkings_cmd_useitem_DrinkPotionCommand'),
    85101444: ('GetRepairByKitPriceCommand', 'read_ru_bdirect_overkings_cmd_useitem_GetRepairByKitPriceCommand', 'write_ru_bdirect_overkings_cmd_useitem_GetRepairByKitPriceCommand'),
    1204630614: ('GetRepairByKitPriceReply', 'read_ru_bdirect_overkings_cmd_useitem_GetRepairByKitPriceReply', 'write_ru_bdirect_overkings_cmd_useitem_GetRepairByKitPriceReply'),
    796888102: ('GetValidSetItemsCommand', 'read_ru_bdirect_overkings_cmd_useitem_GetValidSetItemsCommand', 'write_ru_bdirect_overkings_cmd_useitem_GetValidSetItemsCommand'),
    1670162425: ('GetValidSetItemsReply', 'read_ru_bdirect_overkings_cmd_useitem_GetValidSetItemsReply', 'write_ru_bdirect_overkings_cmd_useitem_GetValidSetItemsReply'),
    1338629708: ('LearnRecipeCommand', 'read_ru_bdirect_overkings_cmd_useitem_LearnRecipeCommand', 'write_ru_bdirect_overkings_cmd_useitem_LearnRecipeCommand'),
    2048345671: ('MutateSpectralItemCommand', 'read_ru_bdirect_overkings_cmd_useitem_MutateSpectralItemCommand', 'write_ru_bdirect_overkings_cmd_useitem_MutateSpectralItemCommand'),
    1660852905: ('MutateToItemCommand', 'read_ru_bdirect_overkings_cmd_useitem_MutateToItemCommand', 'write_ru_bdirect_overkings_cmd_useitem_MutateToItemCommand'),
    1214165471: ('RemoveFromItemSetCommand', 'read_ru_bdirect_overkings_cmd_useitem_RemoveFromItemSetCommand', 'write_ru_bdirect_overkings_cmd_useitem_RemoveFromItemSetCommand'),
    62542835: ('RemoveNegativeBonusesCommand', 'read_ru_bdirect_overkings_cmd_useitem_RemoveNegativeBonusesCommand', 'write_ru_bdirect_overkings_cmd_useitem_RemoveNegativeBonusesCommand'),
    188987974: ('RenameCharacterCommand', 'read_ru_bdirect_overkings_cmd_useitem_RenameCharacterCommand', 'write_ru_bdirect_overkings_cmd_useitem_RenameCharacterCommand'),
    1678716849: ('RenameCharacterReply', 'read_ru_bdirect_overkings_cmd_useitem_RenameCharacterReply', 'write_ru_bdirect_overkings_cmd_useitem_RenameCharacterReply'),
    1498181443: ('RenameClanCommand', 'read_ru_bdirect_overkings_cmd_useitem_RenameClanCommand', 'write_ru_bdirect_overkings_cmd_useitem_RenameClanCommand'),
    342478266: ('RenameClanReply', 'read_ru_bdirect_overkings_cmd_useitem_RenameClanReply', 'write_ru_bdirect_overkings_cmd_useitem_RenameClanReply'),
    1754174363: ('RepairByKitCommand', 'read_ru_bdirect_overkings_cmd_useitem_RepairByKitCommand', 'write_ru_bdirect_overkings_cmd_useitem_RepairByKitCommand'),
    1551749192: ('ReplenishCraftPointsCommand', 'read_ru_bdirect_overkings_cmd_useitem_ReplenishCraftPointsCommand', 'write_ru_bdirect_overkings_cmd_useitem_ReplenishCraftPointsCommand'),
    1828723436: ('ReplenishCraftPointsReply', 'read_ru_bdirect_overkings_cmd_useitem_ReplenishCraftPointsReply', 'write_ru_bdirect_overkings_cmd_useitem_ReplenishCraftPointsReply'),
    1387568793: ('SendProfileGiftCommand', 'read_ru_bdirect_overkings_cmd_useitem_SendProfileGiftCommand', 'write_ru_bdirect_overkings_cmd_useitem_SendProfileGiftCommand'),
    1793074754: ('ShuffleBonusesCommand', 'read_ru_bdirect_overkings_cmd_useitem_ShuffleBonusesCommand', 'write_ru_bdirect_overkings_cmd_useitem_ShuffleBonusesCommand'),
    269605991: ('TeleportCharacterCommand', 'read_ru_bdirect_overkings_cmd_useitem_TeleportCharacterCommand', 'write_ru_bdirect_overkings_cmd_useitem_TeleportCharacterCommand'),
    1976515917: ('UseAbilityBonusCatalystCommand', 'read_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusCatalystCommand', 'write_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusCatalystCommand'),
    1267249033: ('UseAbilityBonusCommand', 'read_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusCommand', 'write_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusCommand'),
    186341523: ('UseAbilityBonusExtractorCommand', 'read_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusExtractorCommand', 'write_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusExtractorCommand'),
    1390107833: ('UseDampCleanerCommand', 'read_ru_bdirect_overkings_cmd_useitem_UseDampCleanerCommand', 'write_ru_bdirect_overkings_cmd_useitem_UseDampCleanerCommand'),
    1676111585: ('UseExperienceGrowthEnablerCommand', 'read_ru_bdirect_overkings_cmd_useitem_UseExperienceGrowthEnablerCommand', 'write_ru_bdirect_overkings_cmd_useitem_UseExperienceGrowthEnablerCommand'),
    840102096: ('UseExperienceNullifierCommand', 'read_ru_bdirect_overkings_cmd_useitem_UseExperienceNullifierCommand', 'write_ru_bdirect_overkings_cmd_useitem_UseExperienceNullifierCommand'),
    1402664225: ('UseForStatusPointsCommand', 'read_ru_bdirect_overkings_cmd_useitem_UseForStatusPointsCommand', 'write_ru_bdirect_overkings_cmd_useitem_UseForStatusPointsCommand'),
    1574626125: ('UseItemCommand', 'read_ru_bdirect_overkings_cmd_useitem_UseItemCommand', 'write_ru_bdirect_overkings_cmd_useitem_UseItemCommand'),
    2091413865: ('UseLotteryTicketCommand', 'read_ru_bdirect_overkings_cmd_useitem_UseLotteryTicketCommand', 'write_ru_bdirect_overkings_cmd_useitem_UseLotteryTicketCommand'),
    62519184: ('UseLotteryTicketReply', 'read_ru_bdirect_overkings_cmd_useitem_UseLotteryTicketReply', 'write_ru_bdirect_overkings_cmd_useitem_UseLotteryTicketReply'),
    559164003: ('UsePvpStaticticsNullifierCommand', 'read_ru_bdirect_overkings_cmd_useitem_UsePvpStaticticsNullifierCommand', 'write_ru_bdirect_overkings_cmd_useitem_UsePvpStaticticsNullifierCommand'),
    1839890769: ('BuyPremiumAccountVkCommand', 'read_ru_bdirect_overkings_cmd_vkvotes_BuyPremiumAccountVkCommand', 'write_ru_bdirect_overkings_cmd_vkvotes_BuyPremiumAccountVkCommand'),
    408839528: ('ConvertVkontakteVotesCommand', 'read_ru_bdirect_overkings_cmd_vkvotes_ConvertVkontakteVotesCommand', 'write_ru_bdirect_overkings_cmd_vkvotes_ConvertVkontakteVotesCommand'),
    1091639251: ('AbstractPage', 'read_ru_bdirect_overkings_dto_AbstractPage', 'write_ru_bdirect_overkings_dto_AbstractPage'),
    557524353: ('ClientGameConstants', 'read_ru_bdirect_overkings_dto_ClientGameConstants', 'write_ru_bdirect_overkings_dto_ClientGameConstants'),
    56794536: ('GlobalCharIdDto', 'read_ru_bdirect_overkings_dto_GlobalCharIdDto', 'write_ru_bdirect_overkings_dto_GlobalCharIdDto'),
    740534242: ('SerialEdge', 'read_ru_bdirect_overkings_dto_SerialEdge', 'write_ru_bdirect_overkings_dto_SerialEdge'),
    315374275: ('SerialPathNode', 'read_ru_bdirect_overkings_dto_SerialPathNode', 'write_ru_bdirect_overkings_dto_SerialPathNode'),
    1563005289: ('SerialPoint', 'read_ru_bdirect_overkings_dto_SerialPoint', 'write_ru_bdirect_overkings_dto_SerialPoint'),
    10102963: ('ServiceBanner', 'read_ru_bdirect_overkings_dto_ServiceBanner', 'write_ru_bdirect_overkings_dto_ServiceBanner'),
    1678466693: ('ServiceBattlefieldBanner', 'read_ru_bdirect_overkings_dto_ServiceBattlefieldBanner', 'write_ru_bdirect_overkings_dto_ServiceBattlefieldBanner'),
    1379231209: ('StatusAuctionState', 'read_ru_bdirect_overkings_dto_StatusAuctionState', 'write_ru_bdirect_overkings_dto_StatusAuctionState'),
    390705383: ('AuthSessionResult', 'read_ru_bdirect_overkings_dto_account_AuthSessionResult', 'write_ru_bdirect_overkings_dto_account_AuthSessionResult'),
    1612461268: ('AuthTrialSessionResult', 'read_ru_bdirect_overkings_dto_account_AuthTrialSessionResult', 'write_ru_bdirect_overkings_dto_account_AuthTrialSessionResult'),
    1486701186: ('DampAction', 'read_ru_bdirect_overkings_dto_admin_DampAction', 'write_ru_bdirect_overkings_dto_admin_DampAction'),
    136487351: ('AdvMap', 'read_ru_bdirect_overkings_dto_advmap_AdvMap', 'write_ru_bdirect_overkings_dto_advmap_AdvMap'),
    1111864504: ('AdvMapEdge', 'read_ru_bdirect_overkings_dto_advmap_AdvMapEdge', 'write_ru_bdirect_overkings_dto_advmap_AdvMapEdge'),
    1304653925: ('AdvMapNode', 'read_ru_bdirect_overkings_dto_advmap_AdvMapNode', 'write_ru_bdirect_overkings_dto_advmap_AdvMapNode'),
    511513676: ('AdvMapPortalInfo', 'read_ru_bdirect_overkings_dto_advmap_AdvMapPortalInfo', 'write_ru_bdirect_overkings_dto_advmap_AdvMapPortalInfo'),
    575214278: ('AdvMapServicePoint', 'read_ru_bdirect_overkings_dto_advmap_AdvMapServicePoint', 'write_ru_bdirect_overkings_dto_advmap_AdvMapServicePoint'),
    739971835: ('AdvMapServicePointInfo', 'read_ru_bdirect_overkings_dto_advmap_AdvMapServicePointInfo', 'write_ru_bdirect_overkings_dto_advmap_AdvMapServicePointInfo'),
    1316776261: ('CastleStateDto', 'read_ru_bdirect_overkings_dto_advmap_CastleStateDto', 'write_ru_bdirect_overkings_dto_advmap_CastleStateDto'),
    831381897: ('LocationInfo', 'read_ru_bdirect_overkings_dto_advmap_LocationInfo', 'write_ru_bdirect_overkings_dto_advmap_LocationInfo'),
    666017897: ('PathEdgeRef', 'read_ru_bdirect_overkings_dto_advmap_PathEdgeRef', 'write_ru_bdirect_overkings_dto_advmap_PathEdgeRef'),
    698848880: ('ResourcePointStateDto', 'read_ru_bdirect_overkings_dto_advmap_ResourcePointStateDto', 'write_ru_bdirect_overkings_dto_advmap_ResourcePointStateDto'),
    642576749: ('ServiceKey', 'read_ru_bdirect_overkings_dto_advmap_ServiceKey', 'write_ru_bdirect_overkings_dto_advmap_ServiceKey'),
    1269830211: ('ServicePointRef', 'read_ru_bdirect_overkings_dto_advmap_ServicePointRef', 'write_ru_bdirect_overkings_dto_advmap_ServicePointRef'),
    164596394: ('JoinSkirmishResult', 'read_ru_bdirect_overkings_dto_arena_JoinSkirmishResult', 'write_ru_bdirect_overkings_dto_arena_JoinSkirmishResult'),
    652517771: ('SkirmishAchieveDto', 'read_ru_bdirect_overkings_dto_arena_SkirmishAchieveDto', 'write_ru_bdirect_overkings_dto_arena_SkirmishAchieveDto'),
    575684511: ('SkirmishInfo', 'read_ru_bdirect_overkings_dto_arena_SkirmishInfo', 'write_ru_bdirect_overkings_dto_arena_SkirmishInfo'),
    921578968: ('SkirmishParticipantDto', 'read_ru_bdirect_overkings_dto_arena_SkirmishParticipantDto', 'write_ru_bdirect_overkings_dto_arena_SkirmishParticipantDto'),
    1460287593: ('SkirmishRewardDto', 'read_ru_bdirect_overkings_dto_arena_SkirmishRewardDto', 'write_ru_bdirect_overkings_dto_arena_SkirmishRewardDto'),
    1298008749: ('SkirmishStateDto', 'read_ru_bdirect_overkings_dto_arena_SkirmishStateDto', 'write_ru_bdirect_overkings_dto_arena_SkirmishStateDto'),
    210902269: ('SkirmishesStateDto', 'read_ru_bdirect_overkings_dto_arena_SkirmishesStateDto', 'write_ru_bdirect_overkings_dto_arena_SkirmishesStateDto'),
    1785419686: ('AuctionLot', 'read_ru_bdirect_overkings_dto_auction_AuctionLot', 'write_ru_bdirect_overkings_dto_auction_AuctionLot'),
    1033152305: ('AuctionQuery', 'read_ru_bdirect_overkings_dto_auction_AuctionQuery', 'write_ru_bdirect_overkings_dto_auction_AuctionQuery'),
    512273467: ('HostInfo', 'read_ru_bdirect_overkings_dto_b2b_HostInfo', 'write_ru_bdirect_overkings_dto_b2b_HostInfo'),
    1352922556: ('ServerId', 'read_ru_bdirect_overkings_dto_b2b_ServerId', 'write_ru_bdirect_overkings_dto_b2b_ServerId'),
    781991380: ('BankContainersDiff', 'read_ru_bdirect_overkings_dto_bank_BankContainersDiff', 'write_ru_bdirect_overkings_dto_bank_BankContainersDiff'),
    725298054: ('BankState', 'read_ru_bdirect_overkings_dto_bank_BankState', 'write_ru_bdirect_overkings_dto_bank_BankState'),
    1080931789: ('SharedBankDiff', 'read_ru_bdirect_overkings_dto_bank_SharedBankDiff', 'write_ru_bdirect_overkings_dto_bank_SharedBankDiff'),
    1738565108: ('BFUnit', 'read_ru_bdirect_overkings_dto_battlefield_BFUnit', 'write_ru_bdirect_overkings_dto_battlefield_BFUnit'),
    295499548: ('BattlefieldAbilityInfo', 'read_ru_bdirect_overkings_dto_battlefield_BattlefieldAbilityInfo', 'write_ru_bdirect_overkings_dto_battlefield_BattlefieldAbilityInfo'),
    677853469: ('BattlefieldAirObject', 'read_ru_bdirect_overkings_dto_battlefield_BattlefieldAirObject', 'write_ru_bdirect_overkings_dto_battlefield_BattlefieldAirObject'),
    1576197612: ('BattlefieldBag', 'read_ru_bdirect_overkings_dto_battlefield_BattlefieldBag', 'write_ru_bdirect_overkings_dto_battlefield_BattlefieldBag'),
    364114682: ('BattlefieldContentInfo', 'read_ru_bdirect_overkings_dto_battlefield_BattlefieldContentInfo', 'write_ru_bdirect_overkings_dto_battlefield_BattlefieldContentInfo'),
    1175242034: ('BattlefieldCorpse', 'read_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse', 'write_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse'),
    1189999607: ('BattlefieldGroundObject', 'read_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObject', 'write_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObject'),
    1602356660: ('BriefPlayerInfo', 'read_ru_bdirect_overkings_dto_battlefield_BriefPlayerInfo', 'write_ru_bdirect_overkings_dto_battlefield_BriefPlayerInfo'),
    846859570: ('CharacterWithAbilities', 'read_ru_bdirect_overkings_dto_battlefield_CharacterWithAbilities', 'write_ru_bdirect_overkings_dto_battlefield_CharacterWithAbilities'),
    650089694: ('FlashLine', 'read_ru_bdirect_overkings_dto_battlefield_FlashLine', 'write_ru_bdirect_overkings_dto_battlefield_FlashLine'),
    1397517363: ('FocusState', 'read_ru_bdirect_overkings_dto_battlefield_FocusState', 'write_ru_bdirect_overkings_dto_battlefield_FocusState'),
    1499182025: ('LootingItemChange', 'read_ru_bdirect_overkings_dto_battlefield_LootingItemChange', 'write_ru_bdirect_overkings_dto_battlefield_LootingItemChange'),
    863880372: ('LootingItemState', 'read_ru_bdirect_overkings_dto_battlefield_LootingItemState', 'write_ru_bdirect_overkings_dto_battlefield_LootingItemState'),
    907840006: ('MonsterLite', 'read_ru_bdirect_overkings_dto_battlefield_MonsterLite', 'write_ru_bdirect_overkings_dto_battlefield_MonsterLite'),
    1901464890: ('Obstacle', 'read_ru_bdirect_overkings_dto_battlefield_Obstacle', 'write_ru_bdirect_overkings_dto_battlefield_Obstacle'),
    906605945: ('ProcAbilityInfo', 'read_ru_bdirect_overkings_dto_battlefield_ProcAbilityInfo', 'write_ru_bdirect_overkings_dto_battlefield_ProcAbilityInfo'),
    2106760846: ('UnitState', 'read_ru_bdirect_overkings_dto_battlefield_UnitState', 'write_ru_bdirect_overkings_dto_battlefield_UnitState'),
    1156368800: ('CastleImmutableDto', 'read_ru_bdirect_overkings_dto_castles_CastleImmutableDto', 'write_ru_bdirect_overkings_dto_castles_CastleImmutableDto'),
    418743301: ('CastleLiteDto', 'read_ru_bdirect_overkings_dto_castles_CastleLiteDto', 'write_ru_bdirect_overkings_dto_castles_CastleLiteDto'),
    933475700: ('BackgroundProfileGiftDto', 'read_ru_bdirect_overkings_dto_chars_BackgroundProfileGiftDto', 'write_ru_bdirect_overkings_dto_chars_BackgroundProfileGiftDto'),
    1133328517: ('CharIdWithClass', 'read_ru_bdirect_overkings_dto_chars_CharIdWithClass', 'write_ru_bdirect_overkings_dto_chars_CharIdWithClass'),
    1175365433: ('CharacterAwaitingDeletion', 'read_ru_bdirect_overkings_dto_chars_CharacterAwaitingDeletion', 'write_ru_bdirect_overkings_dto_chars_CharacterAwaitingDeletion'),
    1091986795: ('CharacterBalance', 'read_ru_bdirect_overkings_dto_chars_CharacterBalance', 'write_ru_bdirect_overkings_dto_chars_CharacterBalance'),
    1162570355: ('CharacterInfo', 'read_ru_bdirect_overkings_dto_chars_CharacterInfo', 'write_ru_bdirect_overkings_dto_chars_CharacterInfo'),
    234587663: ('CharacterLiteDto', 'read_ru_bdirect_overkings_dto_chars_CharacterLiteDto', 'write_ru_bdirect_overkings_dto_chars_CharacterLiteDto'),
    141554122: ('CharacterProgressInfo', 'read_ru_bdirect_overkings_dto_chars_CharacterProgressInfo', 'write_ru_bdirect_overkings_dto_chars_CharacterProgressInfo'),
    1848109756: ('CharacterPublic', 'read_ru_bdirect_overkings_dto_chars_CharacterPublic', 'write_ru_bdirect_overkings_dto_chars_CharacterPublic'),
    1830120435: ('CharacterStatMultiplier', 'read_ru_bdirect_overkings_dto_chars_CharacterStatMultiplier', 'write_ru_bdirect_overkings_dto_chars_CharacterStatMultiplier'),
    770348846: ('CharacterStatsDto', 'read_ru_bdirect_overkings_dto_chars_CharacterStatsDto', 'write_ru_bdirect_overkings_dto_chars_CharacterStatsDto'),
    1278319204: ('DropRestrictions', 'read_ru_bdirect_overkings_dto_chars_DropRestrictions', 'write_ru_bdirect_overkings_dto_chars_DropRestrictions'),
    860476574: ('GroupInfo', 'read_ru_bdirect_overkings_dto_chars_GroupInfo', 'write_ru_bdirect_overkings_dto_chars_GroupInfo'),
    1162053560: ('GroupMember', 'read_ru_bdirect_overkings_dto_chars_GroupMember', 'write_ru_bdirect_overkings_dto_chars_GroupMember'),
    1554994967: ('ProfileGiftDto', 'read_ru_bdirect_overkings_dto_chars_ProfileGiftDto', 'write_ru_bdirect_overkings_dto_chars_ProfileGiftDto'),
    598249121: ('PvPQuota', 'read_ru_bdirect_overkings_dto_chars_PvPQuota', 'write_ru_bdirect_overkings_dto_chars_PvPQuota'),
    1481859304: ('PvPRating', 'read_ru_bdirect_overkings_dto_chars_PvPRating', 'write_ru_bdirect_overkings_dto_chars_PvPRating'),
    418637542: ('PvPStats', 'read_ru_bdirect_overkings_dto_chars_PvPStats', 'write_ru_bdirect_overkings_dto_chars_PvPStats'),
    116607296: ('TooltipCharacterInfo', 'read_ru_bdirect_overkings_dto_chars_TooltipCharacterInfo', 'write_ru_bdirect_overkings_dto_chars_TooltipCharacterInfo'),
    1981951561: ('UniqueEvent', 'read_ru_bdirect_overkings_dto_chars_UniqueEvent', 'write_ru_bdirect_overkings_dto_chars_UniqueEvent'),
    766869896: ('VisualTypeWithAbilities', 'read_ru_bdirect_overkings_dto_chars_VisualTypeWithAbilities', 'write_ru_bdirect_overkings_dto_chars_VisualTypeWithAbilities'),
    310448691: ('AbstractAchieveDto', 'read_ru_bdirect_overkings_dto_chars_achieve_AbstractAchieveDto', 'write_ru_bdirect_overkings_dto_chars_achieve_AbstractAchieveDto'),
    278041268: ('AbstractAchieveGroupDto', 'read_ru_bdirect_overkings_dto_chars_achieve_AbstractAchieveGroupDto', 'write_ru_bdirect_overkings_dto_chars_achieve_AbstractAchieveGroupDto'),
    1038188950: ('CharacterAchievesDto', 'read_ru_bdirect_overkings_dto_chars_achieve_CharacterAchievesDto', 'write_ru_bdirect_overkings_dto_chars_achieve_CharacterAchievesDto'),
    1672639582: ('ConcurrentAchieveDto', 'read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveDto', 'write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveDto'),
    95734153: ('ConcurrentAchieveGroupDto', 'read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveGroupDto', 'write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveGroupDto'),
    2132720289: ('DampCharacterResult', 'read_ru_bdirect_overkings_dto_chars_achieve_DampCharacterResult', 'write_ru_bdirect_overkings_dto_chars_achieve_DampCharacterResult'),
    899803968: ('ProgressAchieveDto', 'read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveDto', 'write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveDto'),
    236651603: ('ProgressAchieveGroupDto', 'read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveGroupDto', 'write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveGroupDto'),
    1027817768: ('RewardDto', 'read_ru_bdirect_overkings_dto_chars_achieve_RewardDto', 'write_ru_bdirect_overkings_dto_chars_achieve_RewardDto'),
    1173340505: ('CharEvent', 'read_ru_bdirect_overkings_dto_chars_events_CharEvent', 'write_ru_bdirect_overkings_dto_chars_events_CharEvent'),
    660822779: ('CharEventRating', 'read_ru_bdirect_overkings_dto_chars_events_CharEventRating', 'write_ru_bdirect_overkings_dto_chars_events_CharEventRating'),
    1217830421: ('AbstractChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_AbstractChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_AbstractChannelIdDto'),
    1797200212: ('BattlefieldChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_BattlefieldChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_BattlefieldChannelIdDto'),
    659095090: ('BattlefieldMessage', 'read_ru_bdirect_overkings_dto_chat_BattlefieldMessage', 'write_ru_bdirect_overkings_dto_chat_BattlefieldMessage'),
    1749218062: ('BattlefieldUser', 'read_ru_bdirect_overkings_dto_chat_BattlefieldUser', 'write_ru_bdirect_overkings_dto_chat_BattlefieldUser'),
    498496156: ('ChannelLocator', 'read_ru_bdirect_overkings_dto_chat_ChannelLocator', 'write_ru_bdirect_overkings_dto_chat_ChannelLocator'),
    41517916: ('ChannelUser', 'read_ru_bdirect_overkings_dto_chat_ChannelUser', 'write_ru_bdirect_overkings_dto_chat_ChannelUser'),
    2130116467: ('ChatChannelDto', 'read_ru_bdirect_overkings_dto_chat_ChatChannelDto', 'write_ru_bdirect_overkings_dto_chat_ChatChannelDto'),
    554977328: ('ChatHistoryData', 'read_ru_bdirect_overkings_dto_chat_ChatHistoryData', 'write_ru_bdirect_overkings_dto_chat_ChatHistoryData'),
    654709420: ('ChatMessage', 'read_ru_bdirect_overkings_dto_chat_ChatMessage', 'write_ru_bdirect_overkings_dto_chat_ChatMessage'),
    41295975: ('CommunityChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_CommunityChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_CommunityChannelIdDto'),
    762170623: ('CustodiansChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_CustodiansChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_CustodiansChannelIdDto'),
    1573869285: ('DirtyLanguageChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_DirtyLanguageChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_DirtyLanguageChannelIdDto'),
    1733630394: ('ExternalAccountPrivateChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_ExternalAccountPrivateChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_ExternalAccountPrivateChannelIdDto'),
    1848972676: ('ForbiddenChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_ForbiddenChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_ForbiddenChannelIdDto'),
    1282404135: ('HelpChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_HelpChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_HelpChannelIdDto'),
    1994921914: ('OnlineCharacterInfo', 'read_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo', 'write_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo'),
    2125952432: ('PrivateChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_PrivateChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_PrivateChannelIdDto'),
    1937858490: ('PublicCommonChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_PublicCommonChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_PublicCommonChannelIdDto'),
    1670426980: ('PublicLfGChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_PublicLfGChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_PublicLfGChannelIdDto'),
    1222753657: ('PublicTradeChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_PublicTradeChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_PublicTradeChannelIdDto'),
    949333256: ('SeparatedChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_SeparatedChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_SeparatedChannelIdDto'),
    1252802830: ('TournamentChannelIdDto', 'read_ru_bdirect_overkings_dto_chat_TournamentChannelIdDto', 'write_ru_bdirect_overkings_dto_chat_TournamentChannelIdDto'),
    1539263586: ('ClanAwardOwner', 'read_ru_bdirect_overkings_dto_clans_ClanAwardOwner', 'write_ru_bdirect_overkings_dto_clans_ClanAwardOwner'),
    1391662529: ('ClanInfoLite', 'read_ru_bdirect_overkings_dto_clans_ClanInfoLite', 'write_ru_bdirect_overkings_dto_clans_ClanInfoLite'),
    553699064: ('ClanLevelDto', 'read_ru_bdirect_overkings_dto_clans_ClanLevelDto', 'write_ru_bdirect_overkings_dto_clans_ClanLevelDto'),
    972443776: ('ClanMemberInfo', 'read_ru_bdirect_overkings_dto_clans_ClanMemberInfo', 'write_ru_bdirect_overkings_dto_clans_ClanMemberInfo'),
    321602728: ('ClanMembersListItem', 'read_ru_bdirect_overkings_dto_clans_ClanMembersListItem', 'write_ru_bdirect_overkings_dto_clans_ClanMembersListItem'),
    616168233: ('ClanNameInfo', 'read_ru_bdirect_overkings_dto_clans_ClanNameInfo', 'write_ru_bdirect_overkings_dto_clans_ClanNameInfo'),
    1801839051: ('ClanRoleDto', 'read_ru_bdirect_overkings_dto_clans_ClanRoleDto', 'write_ru_bdirect_overkings_dto_clans_ClanRoleDto'),
    2002032712: ('PublicClanInfo', 'read_ru_bdirect_overkings_dto_clans_PublicClanInfo', 'write_ru_bdirect_overkings_dto_clans_PublicClanInfo'),
    14410966: ('AbstractInvokeMethodCommand', 'read_ru_bdirect_overkings_dto_cluster_AbstractInvokeMethodCommand', 'write_ru_bdirect_overkings_dto_cluster_AbstractInvokeMethodCommand'),
    1491426863: ('B2CInvocationResult', 'read_ru_bdirect_overkings_dto_cluster_B2CInvocationResult', 'write_ru_bdirect_overkings_dto_cluster_B2CInvocationResult'),
    457308188: ('B2CInvokeMethodCommand', 'read_ru_bdirect_overkings_dto_cluster_B2CInvokeMethodCommand', 'write_ru_bdirect_overkings_dto_cluster_B2CInvokeMethodCommand'),
    1762568090: ('C2BInvokeMethodCommand', 'read_ru_bdirect_overkings_dto_cluster_C2BInvokeMethodCommand', 'write_ru_bdirect_overkings_dto_cluster_C2BInvokeMethodCommand'),
    1356745248: ('GlobalMethodId', 'read_ru_bdirect_overkings_dto_cluster_GlobalMethodId', 'write_ru_bdirect_overkings_dto_cluster_GlobalMethodId'),
    2051167650: ('BonusRecipe', 'read_ru_bdirect_overkings_dto_craft_BonusRecipe', 'write_ru_bdirect_overkings_dto_craft_BonusRecipe'),
    1213478795: ('CraftResult', 'read_ru_bdirect_overkings_dto_craft_CraftResult', 'write_ru_bdirect_overkings_dto_craft_CraftResult'),
    1852626367: ('DisassemblableConfig', 'read_ru_bdirect_overkings_dto_craft_DisassemblableConfig', 'write_ru_bdirect_overkings_dto_craft_DisassemblableConfig'),
    1250605604: ('DisassemblableItem', 'read_ru_bdirect_overkings_dto_craft_DisassemblableItem', 'write_ru_bdirect_overkings_dto_craft_DisassemblableItem'),
    402192636: ('DisassembleResult', 'read_ru_bdirect_overkings_dto_craft_DisassembleResult', 'write_ru_bdirect_overkings_dto_craft_DisassembleResult'),
    1258010351: ('Recipe', 'read_ru_bdirect_overkings_dto_craft_Recipe', 'write_ru_bdirect_overkings_dto_craft_Recipe'),
    938741596: ('RecipesPage', 'read_ru_bdirect_overkings_dto_craft_RecipesPage', 'write_ru_bdirect_overkings_dto_craft_RecipesPage'),
    1062159186: ('ExchangeCategory', 'read_ru_bdirect_overkings_dto_exchange_ExchangeCategory', 'write_ru_bdirect_overkings_dto_exchange_ExchangeCategory'),
    2096658281: ('ExchangeInstantOrderResult', 'read_ru_bdirect_overkings_dto_exchange_ExchangeInstantOrderResult', 'write_ru_bdirect_overkings_dto_exchange_ExchangeInstantOrderResult'),
    1941284078: ('ExchangeItemSummaryDto', 'read_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDto', 'write_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDto'),
    20658192: ('ExchangeItemSummaryDtosPage', 'read_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDtosPage', 'write_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDtosPage'),
    215522097: ('ExchangeOrderBook', 'read_ru_bdirect_overkings_dto_exchange_ExchangeOrderBook', 'write_ru_bdirect_overkings_dto_exchange_ExchangeOrderBook'),
    869232227: ('ExchangeOrderBookEntry', 'read_ru_bdirect_overkings_dto_exchange_ExchangeOrderBookEntry', 'write_ru_bdirect_overkings_dto_exchange_ExchangeOrderBookEntry'),
    867053906: ('ExchangeOrderDto', 'read_ru_bdirect_overkings_dto_exchange_ExchangeOrderDto', 'write_ru_bdirect_overkings_dto_exchange_ExchangeOrderDto'),
    1097281785: ('ExchangeOrderDtosPage', 'read_ru_bdirect_overkings_dto_exchange_ExchangeOrderDtosPage', 'write_ru_bdirect_overkings_dto_exchange_ExchangeOrderDtosPage'),
    904978463: ('ExchangeOrderPrice', 'read_ru_bdirect_overkings_dto_exchange_ExchangeOrderPrice', 'write_ru_bdirect_overkings_dto_exchange_ExchangeOrderPrice'),
    43565330: ('CastleFortLevel', 'read_ru_bdirect_overkings_dto_fort_CastleFortLevel', 'write_ru_bdirect_overkings_dto_fort_CastleFortLevel'),
    1004658682: ('CastleFortState', 'read_ru_bdirect_overkings_dto_fort_CastleFortState', 'write_ru_bdirect_overkings_dto_fort_CastleFortState'),
    2007687317: ('CastleGuardLevel', 'read_ru_bdirect_overkings_dto_fort_CastleGuardLevel', 'write_ru_bdirect_overkings_dto_fort_CastleGuardLevel'),
    1587871172: ('ResourcePointLevel', 'read_ru_bdirect_overkings_dto_fort_ResourcePointLevel', 'write_ru_bdirect_overkings_dto_fort_ResourcePointLevel'),
    1742594860: ('ResourcePointState', 'read_ru_bdirect_overkings_dto_fort_ResourcePointState', 'write_ru_bdirect_overkings_dto_fort_ResourcePointState'),
    654438636: ('ResourceProductivity', 'read_ru_bdirect_overkings_dto_fort_ResourceProductivity', 'write_ru_bdirect_overkings_dto_fort_ResourceProductivity'),
    1881163544: ('ResourceQuantity', 'read_ru_bdirect_overkings_dto_fort_ResourceQuantity', 'write_ru_bdirect_overkings_dto_fort_ResourceQuantity'),
    1729542086: ('InteractionsRestrictionDto', 'read_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionDto', 'write_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionDto'),
    1373144941: ('AbstractItemPrototype', 'read_ru_bdirect_overkings_dto_items_AbstractItemPrototype', 'write_ru_bdirect_overkings_dto_items_AbstractItemPrototype'),
    1800939168: ('BaggedItem', 'read_ru_bdirect_overkings_dto_items_BaggedItem', 'write_ru_bdirect_overkings_dto_items_BaggedItem'),
    656993990: ('ContainerDiff', 'read_ru_bdirect_overkings_dto_items_ContainerDiff', 'write_ru_bdirect_overkings_dto_items_ContainerDiff'),
    100503285: ('ContainersDiff', 'read_ru_bdirect_overkings_dto_items_ContainersDiff', 'write_ru_bdirect_overkings_dto_items_ContainersDiff'),
    430179874: ('InventoryState', 'read_ru_bdirect_overkings_dto_items_InventoryState', 'write_ru_bdirect_overkings_dto_items_InventoryState'),
    935716954: ('ItemBonus', 'read_ru_bdirect_overkings_dto_items_ItemBonus', 'write_ru_bdirect_overkings_dto_items_ItemBonus'),
    1453789903: ('ItemEssential', 'read_ru_bdirect_overkings_dto_items_ItemEssential', 'write_ru_bdirect_overkings_dto_items_ItemEssential'),
    1398759094: ('ItemInstance', 'read_ru_bdirect_overkings_dto_items_ItemInstance', 'write_ru_bdirect_overkings_dto_items_ItemInstance'),
    535634847: ('ItemPrototype', 'read_ru_bdirect_overkings_dto_items_ItemPrototype', 'write_ru_bdirect_overkings_dto_items_ItemPrototype'),
    2127570131: ('ItemSet', 'read_ru_bdirect_overkings_dto_items_ItemSet', 'write_ru_bdirect_overkings_dto_items_ItemSet'),
    2016137852: ('ItemSetBonus', 'read_ru_bdirect_overkings_dto_items_ItemSetBonus', 'write_ru_bdirect_overkings_dto_items_ItemSetBonus'),
    1972115003: ('ItemSetGroup', 'read_ru_bdirect_overkings_dto_items_ItemSetGroup', 'write_ru_bdirect_overkings_dto_items_ItemSetGroup'),
    1188291879: ('PrototypeQuantities', 'read_ru_bdirect_overkings_dto_items_PrototypeQuantities', 'write_ru_bdirect_overkings_dto_items_PrototypeQuantities'),
    1763784202: ('PrototypeQuantity', 'read_ru_bdirect_overkings_dto_items_PrototypeQuantity', 'write_ru_bdirect_overkings_dto_items_PrototypeQuantity'),
    1063340580: ('SharpenPrice', 'read_ru_bdirect_overkings_dto_items_SharpenPrice', 'write_ru_bdirect_overkings_dto_items_SharpenPrice'),
    673116113: ('ImmolateBuff', 'read_ru_bdirect_overkings_dto_levelup_ImmolateBuff', 'write_ru_bdirect_overkings_dto_levelup_ImmolateBuff'),
    1556541501: ('ImmolateBuffConfig', 'read_ru_bdirect_overkings_dto_levelup_ImmolateBuffConfig', 'write_ru_bdirect_overkings_dto_levelup_ImmolateBuffConfig'),
    1163647796: ('ImmolateItemsGroup', 'read_ru_bdirect_overkings_dto_levelup_ImmolateItemsGroup', 'write_ru_bdirect_overkings_dto_levelup_ImmolateItemsGroup'),
    784011462: ('ImmolationConfig', 'read_ru_bdirect_overkings_dto_levelup_ImmolationConfig', 'write_ru_bdirect_overkings_dto_levelup_ImmolationConfig'),
    444203149: ('ImmolationItemsConfig', 'read_ru_bdirect_overkings_dto_levelup_ImmolationItemsConfig', 'write_ru_bdirect_overkings_dto_levelup_ImmolationItemsConfig'),
    1540512262: ('ImmolationRequest', 'read_ru_bdirect_overkings_dto_levelup_ImmolationRequest', 'write_ru_bdirect_overkings_dto_levelup_ImmolationRequest'),
    379846997: ('ImmolationResult', 'read_ru_bdirect_overkings_dto_levelup_ImmolationResult', 'write_ru_bdirect_overkings_dto_levelup_ImmolationResult'),
    1829013308: ('ImmolationState', 'read_ru_bdirect_overkings_dto_levelup_ImmolationState', 'write_ru_bdirect_overkings_dto_levelup_ImmolationState'),
    1751766980: ('LevelUpInfo', 'read_ru_bdirect_overkings_dto_levelup_LevelUpInfo', 'write_ru_bdirect_overkings_dto_levelup_LevelUpInfo'),
    374214819: ('MailMessage', 'read_ru_bdirect_overkings_dto_mail_MailMessage', 'write_ru_bdirect_overkings_dto_mail_MailMessage'),
    417145682: ('MailMessageLite', 'read_ru_bdirect_overkings_dto_mail_MailMessageLite', 'write_ru_bdirect_overkings_dto_mail_MailMessageLite'),
    760136669: ('AttackOfferDto', 'read_ru_bdirect_overkings_dto_pvp_AttackOfferDto', 'write_ru_bdirect_overkings_dto_pvp_AttackOfferDto'),
    1094856893: ('AttackableCharacterDto', 'read_ru_bdirect_overkings_dto_pvp_AttackableCharacterDto', 'write_ru_bdirect_overkings_dto_pvp_AttackableCharacterDto'),
    257506330: ('DefendLevelChangeDto', 'read_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto', 'write_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto'),
    405859560: ('RegisterKillResult', 'read_ru_bdirect_overkings_dto_pvp_RegisterKillResult', 'write_ru_bdirect_overkings_dto_pvp_RegisterKillResult'),
    2056509151: ('ProfessionSkillReward', 'read_ru_bdirect_overkings_dto_quests_ProfessionSkillReward', 'write_ru_bdirect_overkings_dto_quests_ProfessionSkillReward'),
    256507634: ('QuestPrototype', 'read_ru_bdirect_overkings_dto_quests_QuestPrototype', 'write_ru_bdirect_overkings_dto_quests_QuestPrototype'),
    194023537: ('QuestRewards', 'read_ru_bdirect_overkings_dto_quests_QuestRewards', 'write_ru_bdirect_overkings_dto_quests_QuestRewards'),
    1534752705: ('QuestType', 'read_ru_bdirect_overkings_dto_quests_QuestType', 'write_ru_bdirect_overkings_dto_quests_QuestType'),
    2120253379: ('QuestsListItem', 'read_ru_bdirect_overkings_dto_quests_QuestsListItem', 'write_ru_bdirect_overkings_dto_quests_QuestsListItem'),
    852053837: ('AbstractServiceQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_AbstractServiceQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_AbstractServiceQuestObjectivePrototype'),
    530058990: ('CaptureCastleQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_CaptureCastleQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_CaptureCastleQuestObjectivePrototype'),
    1423387572: ('CaptureResourcePointQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_CaptureResourcePointQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_CaptureResourcePointQuestObjectivePrototype'),
    2121525475: ('CollectMoneyQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_CollectMoneyQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_CollectMoneyQuestObjectivePrototype'),
    888622609: ('CollectQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_CollectQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_CollectQuestObjectivePrototype'),
    1391235210: ('CollectStatusQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_CollectStatusQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_CollectStatusQuestObjectivePrototype'),
    582005308: ('EnterServiceQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_EnterServiceQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_EnterServiceQuestObjectivePrototype'),
    1891450085: ('GainStatusQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_GainStatusQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_GainStatusQuestObjectivePrototype'),
    1688909111: ('KillPlayerQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_KillPlayerQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_KillPlayerQuestObjectivePrototype'),
    1763596000: ('KillQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_KillQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_KillQuestObjectivePrototype'),
    2061526509: ('LinkSocialQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_LinkSocialQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_LinkSocialQuestObjectivePrototype'),
    1621713436: ('PillageResourcePointQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_PillageResourcePointQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_PillageResourcePointQuestObjectivePrototype'),
    390709466: ('QuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_QuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_QuestObjectivePrototype'),
    324202796: ('QuestObjectiveStatus', 'read_ru_bdirect_overkings_dto_quests_objectives_QuestObjectiveStatus', 'write_ru_bdirect_overkings_dto_quests_objectives_QuestObjectiveStatus'),
    1477329287: ('SkirmishQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_SkirmishQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_SkirmishQuestObjectivePrototype'),
    536875007: ('TournamentParticipateQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_TournamentParticipateQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_TournamentParticipateQuestObjectivePrototype'),
    188230059: ('TournamentQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_TournamentQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_TournamentQuestObjectivePrototype'),
    105876021: ('TournamentReachRoundQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_TournamentReachRoundQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_TournamentReachRoundQuestObjectivePrototype'),
    305087407: ('TournamentStandingQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_TournamentStandingQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_TournamentStandingQuestObjectivePrototype'),
    705477962: ('TournamentWinRoundQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_TournamentWinRoundQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_TournamentWinRoundQuestObjectivePrototype'),
    438902841: ('UseQuestObjectivePrototype', 'read_ru_bdirect_overkings_dto_quests_objectives_UseQuestObjectivePrototype', 'write_ru_bdirect_overkings_dto_quests_objectives_UseQuestObjectivePrototype'),
    222755476: ('QuickPanelConfig', 'read_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig', 'write_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig'),
    822555280: ('ArenaRatingEntry', 'read_ru_bdirect_overkings_dto_ratings_ArenaRatingEntry', 'write_ru_bdirect_overkings_dto_ratings_ArenaRatingEntry'),
    176181737: ('ArenaRewardDto', 'read_ru_bdirect_overkings_dto_ratings_ArenaRewardDto', 'write_ru_bdirect_overkings_dto_ratings_ArenaRewardDto'),
    972890914: ('CharacterAchieveRatingEntry', 'read_ru_bdirect_overkings_dto_ratings_CharacterAchieveRatingEntry', 'write_ru_bdirect_overkings_dto_ratings_CharacterAchieveRatingEntry'),
    230718345: ('CharacterPvPRatingEntry', 'read_ru_bdirect_overkings_dto_ratings_CharacterPvPRatingEntry', 'write_ru_bdirect_overkings_dto_ratings_CharacterPvPRatingEntry'),
    754897946: ('CharacterTournamentRatingEntry', 'read_ru_bdirect_overkings_dto_ratings_CharacterTournamentRatingEntry', 'write_ru_bdirect_overkings_dto_ratings_CharacterTournamentRatingEntry'),
    1858529613: ('ClanRatingEntry', 'read_ru_bdirect_overkings_dto_ratings_ClanRatingEntry', 'write_ru_bdirect_overkings_dto_ratings_ClanRatingEntry'),
    954449294: ('RatingQuery', 'read_ru_bdirect_overkings_dto_ratings_RatingQuery', 'write_ru_bdirect_overkings_dto_ratings_RatingQuery'),
    2010361648: ('ClanRelationDto', 'read_ru_bdirect_overkings_dto_relations_ClanRelationDto', 'write_ru_bdirect_overkings_dto_relations_ClanRelationDto'),
    104313993: ('ClanRelations', 'read_ru_bdirect_overkings_dto_relations_ClanRelations', 'write_ru_bdirect_overkings_dto_relations_ClanRelations'),
    1311049411: ('RelatedCharacter', 'read_ru_bdirect_overkings_dto_relations_RelatedCharacter', 'write_ru_bdirect_overkings_dto_relations_RelatedCharacter'),
    2141996268: ('InstanceId', 'read_ru_bdirect_overkings_dto_services_InstanceId', 'write_ru_bdirect_overkings_dto_services_InstanceId'),
    340715697: ('ServiceBindingPoint', 'read_ru_bdirect_overkings_dto_services_ServiceBindingPoint', 'write_ru_bdirect_overkings_dto_services_ServiceBindingPoint'),
    1038887386: ('ServiceDescription', 'read_ru_bdirect_overkings_dto_services_ServiceDescription', 'write_ru_bdirect_overkings_dto_services_ServiceDescription'),
    1563791443: ('ServiceInfo', 'read_ru_bdirect_overkings_dto_services_ServiceInfo', 'write_ru_bdirect_overkings_dto_services_ServiceInfo'),
    468415511: ('ServiceInstanceDescription', 'read_ru_bdirect_overkings_dto_services_ServiceInstanceDescription', 'write_ru_bdirect_overkings_dto_services_ServiceInstanceDescription'),
    1961699040: ('ServiceInstanceId', 'read_ru_bdirect_overkings_dto_services_ServiceInstanceId', 'write_ru_bdirect_overkings_dto_services_ServiceInstanceId'),
    288569868: ('ServiceLock', 'read_ru_bdirect_overkings_dto_services_ServiceLock', 'write_ru_bdirect_overkings_dto_services_ServiceLock'),
    1595022935: ('BuyBackSlotDto', 'read_ru_bdirect_overkings_dto_shop_BuyBackSlotDto', 'write_ru_bdirect_overkings_dto_shop_BuyBackSlotDto'),
    2002598121: ('ShopInfo', 'read_ru_bdirect_overkings_dto_shop_ShopInfo', 'write_ru_bdirect_overkings_dto_shop_ShopInfo'),
    1135130433: ('ShopPrice', 'read_ru_bdirect_overkings_dto_shop_ShopPrice', 'write_ru_bdirect_overkings_dto_shop_ShopPrice'),
    1075258783: ('ShopSlotDto', 'read_ru_bdirect_overkings_dto_shop_ShopSlotDto', 'write_ru_bdirect_overkings_dto_shop_ShopSlotDto'),
    359766859: ('ShopSlotsSet', 'read_ru_bdirect_overkings_dto_shop_ShopSlotsSet', 'write_ru_bdirect_overkings_dto_shop_ShopSlotsSet'),
    1178520212: ('AuthToken', 'read_ru_bdirect_overkings_dto_site_AuthToken', 'write_ru_bdirect_overkings_dto_site_AuthToken'),
    315805961: ('ServerSocialLink', 'read_ru_bdirect_overkings_dto_social_ServerSocialLink', 'write_ru_bdirect_overkings_dto_social_ServerSocialLink'),
    1877618515: ('SocialData', 'read_ru_bdirect_overkings_dto_social_SocialData', 'write_ru_bdirect_overkings_dto_social_SocialData'),
    189446719: ('SocialLink', 'read_ru_bdirect_overkings_dto_social_SocialLink', 'write_ru_bdirect_overkings_dto_social_SocialLink'),
    280539909: ('ItemBonusInstance', 'read_ru_bdirect_overkings_dto_stats_ItemBonusInstance', 'write_ru_bdirect_overkings_dto_stats_ItemBonusInstance'),
    359382328: ('Stat', 'read_ru_bdirect_overkings_dto_stats_Stat', 'write_ru_bdirect_overkings_dto_stats_Stat'),
    1934342869: ('StatBase', 'read_ru_bdirect_overkings_dto_stats_StatBase', 'write_ru_bdirect_overkings_dto_stats_StatBase'),
    330182993: ('StatKey', 'read_ru_bdirect_overkings_dto_stats_StatKey', 'write_ru_bdirect_overkings_dto_stats_StatKey'),
    2028480941: ('StatOpContainer', 'read_ru_bdirect_overkings_dto_stats_StatOpContainer', 'write_ru_bdirect_overkings_dto_stats_StatOpContainer'),
    488989758: ('StatVariation', 'read_ru_bdirect_overkings_dto_stats_StatVariation', 'write_ru_bdirect_overkings_dto_stats_StatVariation'),
    1883563278: ('StatVariationInstance', 'read_ru_bdirect_overkings_dto_stats_StatVariationInstance', 'write_ru_bdirect_overkings_dto_stats_StatVariationInstance'),
    1564152706: ('ClientConfig', 'read_ru_bdirect_overkings_dto_system_ClientConfig', 'write_ru_bdirect_overkings_dto_system_ClientConfig'),
    2058229431: ('ClientGameConfig', 'read_ru_bdirect_overkings_dto_system_ClientGameConfig', 'write_ru_bdirect_overkings_dto_system_ClientGameConfig'),
    1334035608: ('SimpleTextDto', 'read_ru_bdirect_overkings_dto_text_SimpleTextDto', 'write_ru_bdirect_overkings_dto_text_SimpleTextDto'),
    646697953: ('SkirmishRewardTextDto', 'read_ru_bdirect_overkings_dto_text_SkirmishRewardTextDto', 'write_ru_bdirect_overkings_dto_text_SkirmishRewardTextDto'),
    1629005965: ('TemplateTextDto', 'read_ru_bdirect_overkings_dto_text_TemplateTextDto', 'write_ru_bdirect_overkings_dto_text_TemplateTextDto'),
    1406190498: ('TemplateTextDtoContextEntry', 'read_ru_bdirect_overkings_dto_text_TemplateTextDtoContextEntry', 'write_ru_bdirect_overkings_dto_text_TemplateTextDtoContextEntry'),
    1742196285: ('TextDto', 'read_ru_bdirect_overkings_dto_text_TextDto', 'write_ru_bdirect_overkings_dto_text_TextDto'),
    1726654178: ('GlobalVotingId', 'read_ru_bdirect_overkings_dto_tournament_GlobalVotingId', 'write_ru_bdirect_overkings_dto_tournament_GlobalVotingId'),
    1864597110: ('TournamentGame', 'read_ru_bdirect_overkings_dto_tournament_TournamentGame', 'write_ru_bdirect_overkings_dto_tournament_TournamentGame'),
    1903038553: ('TournamentGameId', 'read_ru_bdirect_overkings_dto_tournament_TournamentGameId', 'write_ru_bdirect_overkings_dto_tournament_TournamentGameId'),
    1225075608: ('TournamentGameResult', 'read_ru_bdirect_overkings_dto_tournament_TournamentGameResult', 'write_ru_bdirect_overkings_dto_tournament_TournamentGameResult'),
    1904774107: ('TournamentGameTeamState', 'read_ru_bdirect_overkings_dto_tournament_TournamentGameTeamState', 'write_ru_bdirect_overkings_dto_tournament_TournamentGameTeamState'),
    227270218: ('TournamentJoinResult', 'read_ru_bdirect_overkings_dto_tournament_TournamentJoinResult', 'write_ru_bdirect_overkings_dto_tournament_TournamentJoinResult'),
    758186453: ('TournamentLite', 'read_ru_bdirect_overkings_dto_tournament_TournamentLite', 'write_ru_bdirect_overkings_dto_tournament_TournamentLite'),
    304820736: ('TournamentName', 'read_ru_bdirect_overkings_dto_tournament_TournamentName', 'write_ru_bdirect_overkings_dto_tournament_TournamentName'),
    1449690176: ('TournamentReminder', 'read_ru_bdirect_overkings_dto_tournament_TournamentReminder', 'write_ru_bdirect_overkings_dto_tournament_TournamentReminder'),
    742308017: ('TournamentRound', 'read_ru_bdirect_overkings_dto_tournament_TournamentRound', 'write_ru_bdirect_overkings_dto_tournament_TournamentRound'),
    1722621198: ('LooseCountGroup', 'read_ru_bdirect_overkings_dto_tournament_b2b_LooseCountGroup', 'write_ru_bdirect_overkings_dto_tournament_b2b_LooseCountGroup'),
    696983758: ('JuniorCharacterConfigDto', 'read_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterConfigDto', 'write_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterConfigDto'),
    301215202: ('JuniorCharacterDto', 'read_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterDto', 'write_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterDto'),
    815214065: ('JuniorConfigDto', 'read_ru_bdirect_overkings_dto_tournament_config_JuniorConfigDto', 'write_ru_bdirect_overkings_dto_tournament_config_JuniorConfigDto'),
    722718771: ('AbstractTournamentInfo', 'read_ru_bdirect_overkings_dto_tournament_info_AbstractTournamentInfo', 'write_ru_bdirect_overkings_dto_tournament_info_AbstractTournamentInfo'),
    70277170: ('FinishedTournamentInfo', 'read_ru_bdirect_overkings_dto_tournament_info_FinishedTournamentInfo', 'write_ru_bdirect_overkings_dto_tournament_info_FinishedTournamentInfo'),
    2112162385: ('OngoingTournamentInfo', 'read_ru_bdirect_overkings_dto_tournament_info_OngoingTournamentInfo', 'write_ru_bdirect_overkings_dto_tournament_info_OngoingTournamentInfo'),
    968331238: ('PreparingTournamentInfo', 'read_ru_bdirect_overkings_dto_tournament_info_PreparingTournamentInfo', 'write_ru_bdirect_overkings_dto_tournament_info_PreparingTournamentInfo'),
    1270555096: ('TournamentReward', 'read_ru_bdirect_overkings_dto_tournament_info_TournamentReward', 'write_ru_bdirect_overkings_dto_tournament_info_TournamentReward'),
    1506524363: ('TournamentRewardItemOption', 'read_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOption', 'write_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOption'),
    1293631339: ('TournamentRewardItemOptions', 'read_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOptions', 'write_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOptions'),
    925084826: ('TournamentRewardStatus', 'read_ru_bdirect_overkings_dto_tournament_info_TournamentRewardStatus', 'write_ru_bdirect_overkings_dto_tournament_info_TournamentRewardStatus'),
    494848309: ('AbstractTournamentsListItem', 'read_ru_bdirect_overkings_dto_tournament_list_AbstractTournamentsListItem', 'write_ru_bdirect_overkings_dto_tournament_list_AbstractTournamentsListItem'),
    1338582789: ('FinishedTournamentListItem', 'read_ru_bdirect_overkings_dto_tournament_list_FinishedTournamentListItem', 'write_ru_bdirect_overkings_dto_tournament_list_FinishedTournamentListItem'),
    151291512: ('OngoingTournamentListItem', 'read_ru_bdirect_overkings_dto_tournament_list_OngoingTournamentListItem', 'write_ru_bdirect_overkings_dto_tournament_list_OngoingTournamentListItem'),
    817690876: ('PreparingTournamentListItem', 'read_ru_bdirect_overkings_dto_tournament_list_PreparingTournamentListItem', 'write_ru_bdirect_overkings_dto_tournament_list_PreparingTournamentListItem'),
    568611409: ('TournamentRewardLite', 'read_ru_bdirect_overkings_dto_tournament_list_TournamentRewardLite', 'write_ru_bdirect_overkings_dto_tournament_list_TournamentRewardLite'),
    805258681: ('AbstractTournamentRoundStartNotify', 'read_ru_bdirect_overkings_dto_tournament_notify_AbstractTournamentRoundStartNotify', 'write_ru_bdirect_overkings_dto_tournament_notify_AbstractTournamentRoundStartNotify'),
    1808369697: ('TournamentAnnouncedNotify', 'read_ru_bdirect_overkings_dto_tournament_notify_TournamentAnnouncedNotify', 'write_ru_bdirect_overkings_dto_tournament_notify_TournamentAnnouncedNotify'),
    916263345: ('TournamentAutoWinNotify', 'read_ru_bdirect_overkings_dto_tournament_notify_TournamentAutoWinNotify', 'write_ru_bdirect_overkings_dto_tournament_notify_TournamentAutoWinNotify'),
    1963841172: ('TournamentCooldownNotify', 'read_ru_bdirect_overkings_dto_tournament_notify_TournamentCooldownNotify', 'write_ru_bdirect_overkings_dto_tournament_notify_TournamentCooldownNotify'),
    1266088729: ('TournamentFinishNotify', 'read_ru_bdirect_overkings_dto_tournament_notify_TournamentFinishNotify', 'write_ru_bdirect_overkings_dto_tournament_notify_TournamentFinishNotify'),
    1339605706: ('TournamentLeaveNotify', 'read_ru_bdirect_overkings_dto_tournament_notify_TournamentLeaveNotify', 'write_ru_bdirect_overkings_dto_tournament_notify_TournamentLeaveNotify'),
    699643630: ('TournamentRatingChangedNotify', 'read_ru_bdirect_overkings_dto_tournament_notify_TournamentRatingChangedNotify', 'write_ru_bdirect_overkings_dto_tournament_notify_TournamentRatingChangedNotify'),
    797022201: ('TournamentRoundStartNotify', 'read_ru_bdirect_overkings_dto_tournament_notify_TournamentRoundStartNotify', 'write_ru_bdirect_overkings_dto_tournament_notify_TournamentRoundStartNotify'),
    10911343: ('TournamentStartNotify', 'read_ru_bdirect_overkings_dto_tournament_notify_TournamentStartNotify', 'write_ru_bdirect_overkings_dto_tournament_notify_TournamentStartNotify'),
    1221685075: ('TeamDto', 'read_ru_bdirect_overkings_dto_tournament_team_TeamDto', 'write_ru_bdirect_overkings_dto_tournament_team_TeamDto'),
    2024465081: ('TeamParticipantDto', 'read_ru_bdirect_overkings_dto_tournament_team_TeamParticipantDto', 'write_ru_bdirect_overkings_dto_tournament_team_TeamParticipantDto'),
    741069567: ('TeamParticipantWithReward', 'read_ru_bdirect_overkings_dto_tournament_team_TeamParticipantWithReward', 'write_ru_bdirect_overkings_dto_tournament_team_TeamParticipantWithReward'),
    1473240239: ('TeamWithRewards', 'read_ru_bdirect_overkings_dto_tournament_team_TeamWithRewards', 'write_ru_bdirect_overkings_dto_tournament_team_TeamWithRewards'),
    1948979853: ('TeamsPage', 'read_ru_bdirect_overkings_dto_tournament_team_TeamsPage', 'write_ru_bdirect_overkings_dto_tournament_team_TeamsPage'),
    1676001684: ('TradeProposition', 'read_ru_bdirect_overkings_dto_trade_TradeProposition', 'write_ru_bdirect_overkings_dto_trade_TradeProposition'),
    1381335034: ('TunnelPacket', 'read_ru_bdirect_overkings_dto_tunnel_TunnelPacket', 'write_ru_bdirect_overkings_dto_tunnel_TunnelPacket'),
    894881991: ('ItemUpgradeInfo', 'read_ru_bdirect_overkings_dto_upgrade_ItemUpgradeInfo', 'write_ru_bdirect_overkings_dto_upgrade_ItemUpgradeInfo'),
    861361931: ('InvocationType', 'read_lmbrd_zn_meta_InvocationType', 'write_lmbrd_zn_meta_InvocationType'),
    1442545175: ('DuelResult', 'read_ru_bdirect_overkings_cmd_battlefield_DuelResult', 'write_ru_bdirect_overkings_cmd_battlefield_DuelResult'),
    12506556: ('RuneType', 'read_ru_bdirect_overkings_cmd_battlefield_ability_RuneType', 'write_ru_bdirect_overkings_cmd_battlefield_ability_RuneType'),
    1000185146: ('CommandError', 'read_ru_bdirect_overkings_cmd_error_CommandError', 'write_ru_bdirect_overkings_cmd_error_CommandError'),
    822316333: ('CommandErrorSubCode', 'read_ru_bdirect_overkings_cmd_error_CommandErrorSubCode', 'write_ru_bdirect_overkings_cmd_error_CommandErrorSubCode'),
    731531258: ('ContainersFamily', 'read_ru_bdirect_overkings_cmd_itemizer_ContainersFamily', 'write_ru_bdirect_overkings_cmd_itemizer_ContainersFamily'),
    1860851078: ('ProposalResponseType', 'read_ru_bdirect_overkings_cmd_proposals_ProposalResponseType', 'write_ru_bdirect_overkings_cmd_proposals_ProposalResponseType'),
    1123380854: ('ClientTopNotifyType', 'read_ru_bdirect_overkings_cmd_services_ClientTopNotifyType', 'write_ru_bdirect_overkings_cmd_services_ClientTopNotifyType'),
    966625241: ('AccountSourceId', 'read_ru_bdirect_overkings_dto_AccountSourceId', 'write_ru_bdirect_overkings_dto_AccountSourceId'),
    423705985: ('ClientType', 'read_ru_bdirect_overkings_dto_ClientType', 'write_ru_bdirect_overkings_dto_ClientType'),
    1815736556: ('ClusterId', 'read_ru_bdirect_overkings_dto_ClusterId', 'write_ru_bdirect_overkings_dto_ClusterId'),
    2063210260: ('AccountPermission', 'read_ru_bdirect_overkings_dto_account_AccountPermission', 'write_ru_bdirect_overkings_dto_account_AccountPermission'),
    640170836: ('AccountRole', 'read_ru_bdirect_overkings_dto_account_AccountRole', 'write_ru_bdirect_overkings_dto_account_AccountRole'),
    296202944: ('DampLevel', 'read_ru_bdirect_overkings_dto_admin_DampLevel', 'write_ru_bdirect_overkings_dto_admin_DampLevel'),
    619267612: ('DampReason', 'read_ru_bdirect_overkings_dto_admin_DampReason', 'write_ru_bdirect_overkings_dto_admin_DampReason'),
    1844913484: ('CastleLocation', 'read_ru_bdirect_overkings_dto_advmap_CastleLocation', 'write_ru_bdirect_overkings_dto_advmap_CastleLocation'),
    531011683: ('CastleStatus', 'read_ru_bdirect_overkings_dto_advmap_CastleStatus', 'write_ru_bdirect_overkings_dto_advmap_CastleStatus'),
    318386172: ('PortalType', 'read_ru_bdirect_overkings_dto_advmap_PortalType', 'write_ru_bdirect_overkings_dto_advmap_PortalType'),
    2030599752: ('ResourcePointStatus', 'read_ru_bdirect_overkings_dto_advmap_ResourcePointStatus', 'write_ru_bdirect_overkings_dto_advmap_ResourcePointStatus'),
    149028698: ('TeleportKind', 'read_ru_bdirect_overkings_dto_advmap_TeleportKind', 'write_ru_bdirect_overkings_dto_advmap_TeleportKind'),
    60897772: ('ArenaState', 'read_ru_bdirect_overkings_dto_arena_ArenaState', 'write_ru_bdirect_overkings_dto_arena_ArenaState'),
    2012608566: ('SkirmishAchieveName', 'read_ru_bdirect_overkings_dto_arena_SkirmishAchieveName', 'write_ru_bdirect_overkings_dto_arena_SkirmishAchieveName'),
    1617167228: ('SkirmishStatus', 'read_ru_bdirect_overkings_dto_arena_SkirmishStatus', 'write_ru_bdirect_overkings_dto_arena_SkirmishStatus'),
    2082662310: ('AuctionLotBidStatus', 'read_ru_bdirect_overkings_dto_auction_AuctionLotBidStatus', 'write_ru_bdirect_overkings_dto_auction_AuctionLotBidStatus'),
    449088579: ('AuctionLotTime', 'read_ru_bdirect_overkings_dto_auction_AuctionLotTime', 'write_ru_bdirect_overkings_dto_auction_AuctionLotTime'),
    628625852: ('AuctionSearchScope', 'read_ru_bdirect_overkings_dto_auction_AuctionSearchScope', 'write_ru_bdirect_overkings_dto_auction_AuctionSearchScope'),
    2116086669: ('AuctionSortField', 'read_ru_bdirect_overkings_dto_auction_AuctionSortField', 'write_ru_bdirect_overkings_dto_auction_AuctionSortField'),
    218569: ('BattleKind', 'read_ru_bdirect_overkings_dto_battlefield_BattleKind', 'write_ru_bdirect_overkings_dto_battlefield_BattleKind'),
    189762940: ('BattlefieldGroundObjectType', 'read_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObjectType', 'write_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObjectType'),
    1813662919: ('BattlefieldKind', 'read_ru_bdirect_overkings_dto_battlefield_BattlefieldKind', 'write_ru_bdirect_overkings_dto_battlefield_BattlefieldKind'),
    597554: ('BossPhaseKind', 'read_ru_bdirect_overkings_dto_battlefield_BossPhaseKind', 'write_ru_bdirect_overkings_dto_battlefield_BossPhaseKind'),
    1881174877: ('DifficultyActivatorKind', 'read_ru_bdirect_overkings_dto_battlefield_DifficultyActivatorKind', 'write_ru_bdirect_overkings_dto_battlefield_DifficultyActivatorKind'),
    832456460: ('DifficultyLevel', 'read_ru_bdirect_overkings_dto_battlefield_DifficultyLevel', 'write_ru_bdirect_overkings_dto_battlefield_DifficultyLevel'),
    268093953: ('FixedGeoObjectRole', 'read_ru_bdirect_overkings_dto_battlefield_FixedGeoObjectRole', 'write_ru_bdirect_overkings_dto_battlefield_FixedGeoObjectRole'),
    260357345: ('LootingBet', 'read_ru_bdirect_overkings_dto_battlefield_LootingBet', 'write_ru_bdirect_overkings_dto_battlefield_LootingBet'),
    1826715890: ('MonsterKind', 'read_ru_bdirect_overkings_dto_battlefield_MonsterKind', 'write_ru_bdirect_overkings_dto_battlefield_MonsterKind'),
    1176664379: ('MonsterSkill', 'read_ru_bdirect_overkings_dto_battlefield_MonsterSkill', 'write_ru_bdirect_overkings_dto_battlefield_MonsterSkill'),
    1322664864: ('ProcActivationCause', 'read_ru_bdirect_overkings_dto_battlefield_ProcActivationCause', 'write_ru_bdirect_overkings_dto_battlefield_ProcActivationCause'),
    1128200548: ('UnitFocus', 'read_ru_bdirect_overkings_dto_battlefield_UnitFocus', 'write_ru_bdirect_overkings_dto_battlefield_UnitFocus'),
    460905907: ('UnitRelation', 'read_ru_bdirect_overkings_dto_battlefield_UnitRelation', 'write_ru_bdirect_overkings_dto_battlefield_UnitRelation'),
    572167664: ('BuffGroupName', 'read_ru_bdirect_overkings_dto_buffs_BuffGroupName', 'write_ru_bdirect_overkings_dto_buffs_BuffGroupName'),
    1755216984: ('CharClass', 'read_ru_bdirect_overkings_dto_chars_CharClass', 'write_ru_bdirect_overkings_dto_chars_CharClass'),
    39481779: ('CharacterOperation', 'read_ru_bdirect_overkings_dto_chars_CharacterOperation', 'write_ru_bdirect_overkings_dto_chars_CharacterOperation'),
    743622645: ('HandItemType', 'read_ru_bdirect_overkings_dto_chars_HandItemType', 'write_ru_bdirect_overkings_dto_chars_HandItemType'),
    1912872784: ('PatternType', 'read_ru_bdirect_overkings_dto_chars_PatternType', 'write_ru_bdirect_overkings_dto_chars_PatternType'),
    241153718: ('SlotType', 'read_ru_bdirect_overkings_dto_chars_SlotType', 'write_ru_bdirect_overkings_dto_chars_SlotType'),
    420014493: ('UniqueEventType', 'read_ru_bdirect_overkings_dto_chars_UniqueEventType', 'write_ru_bdirect_overkings_dto_chars_UniqueEventType'),
    1313989489: ('VisualType', 'read_ru_bdirect_overkings_dto_chars_VisualType', 'write_ru_bdirect_overkings_dto_chars_VisualType'),
    1844268453: ('VisualTypeEffect', 'read_ru_bdirect_overkings_dto_chars_VisualTypeEffect', 'write_ru_bdirect_overkings_dto_chars_VisualTypeEffect'),
    1976738119: ('AchieveGroupName', 'read_ru_bdirect_overkings_dto_chars_achieve_AchieveGroupName', 'write_ru_bdirect_overkings_dto_chars_achieve_AchieveGroupName'),
    80731902: ('AchieveType', 'read_ru_bdirect_overkings_dto_chars_achieve_AchieveType', 'write_ru_bdirect_overkings_dto_chars_achieve_AchieveType'),
    182463305: ('ConcurrentAchieveKind', 'read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveKind', 'write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveKind'),
    1862789528: ('ConcurrentAchieveName', 'read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveName', 'write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveName'),
    856819075: ('ProgressAchieveName', 'read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveName', 'write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveName'),
    707518860: ('CharEventType', 'read_ru_bdirect_overkings_dto_chars_events_CharEventType', 'write_ru_bdirect_overkings_dto_chars_events_CharEventType'),
    1995815034: ('CrisisEventType', 'read_ru_bdirect_overkings_dto_chars_events_CrisisEventType', 'write_ru_bdirect_overkings_dto_chars_events_CrisisEventType'),
    1394291409: ('ShopCategory', 'read_ru_bdirect_overkings_dto_chars_events_ShopCategory', 'write_ru_bdirect_overkings_dto_chars_events_ShopCategory'),
    2044693671: ('ChannelType2', 'read_ru_bdirect_overkings_dto_chat_ChannelType2', 'write_ru_bdirect_overkings_dto_chat_ChannelType2'),
    678068416: ('JoinChannelResult', 'read_ru_bdirect_overkings_dto_chat_JoinChannelResult', 'write_ru_bdirect_overkings_dto_chat_JoinChannelResult'),
    1416690238: ('SendMessageResult', 'read_ru_bdirect_overkings_dto_chat_SendMessageResult', 'write_ru_bdirect_overkings_dto_chat_SendMessageResult'),
    441260913: ('ClanAwardName', 'read_ru_bdirect_overkings_dto_clans_ClanAwardName', 'write_ru_bdirect_overkings_dto_clans_ClanAwardName'),
    825530910: ('ClanPermission', 'read_ru_bdirect_overkings_dto_clans_ClanPermission', 'write_ru_bdirect_overkings_dto_clans_ClanPermission'),
    744943157: ('ClanRoleType', 'read_ru_bdirect_overkings_dto_clans_ClanRoleType', 'write_ru_bdirect_overkings_dto_clans_ClanRoleType'),
    1634095111: ('CapitalConfiguration', 'read_ru_bdirect_overkings_dto_config_CapitalConfiguration', 'write_ru_bdirect_overkings_dto_config_CapitalConfiguration'),
    1009833147: ('ExchangeOrderDuration', 'read_ru_bdirect_overkings_dto_exchange_ExchangeOrderDuration', 'write_ru_bdirect_overkings_dto_exchange_ExchangeOrderDuration'),
    1273196329: ('ExchangeOrderType', 'read_ru_bdirect_overkings_dto_exchange_ExchangeOrderType', 'write_ru_bdirect_overkings_dto_exchange_ExchangeOrderType'),
    1769216461: ('InteractionType', 'read_ru_bdirect_overkings_dto_interactions_InteractionType', 'write_ru_bdirect_overkings_dto_interactions_InteractionType'),
    369427827: ('InteractionsRestrictionGroup', 'read_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionGroup', 'write_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionGroup'),
    293142968: ('ContainerType', 'read_ru_bdirect_overkings_dto_items_ContainerType', 'write_ru_bdirect_overkings_dto_items_ContainerType'),
    332269594: ('CraftToolType', 'read_ru_bdirect_overkings_dto_items_CraftToolType', 'write_ru_bdirect_overkings_dto_items_CraftToolType'),
    633497757: ('ItemBindingTime', 'read_ru_bdirect_overkings_dto_items_ItemBindingTime', 'write_ru_bdirect_overkings_dto_items_ItemBindingTime'),
    964122639: ('ItemBindingType', 'read_ru_bdirect_overkings_dto_items_ItemBindingType', 'write_ru_bdirect_overkings_dto_items_ItemBindingType'),
    273389242: ('ItemPotionType', 'read_ru_bdirect_overkings_dto_items_ItemPotionType', 'write_ru_bdirect_overkings_dto_items_ItemPotionType'),
    955417297: ('ItemRarity', 'read_ru_bdirect_overkings_dto_items_ItemRarity', 'write_ru_bdirect_overkings_dto_items_ItemRarity'),
    297570562: ('ItemTier', 'read_ru_bdirect_overkings_dto_items_ItemTier', 'write_ru_bdirect_overkings_dto_items_ItemTier'),
    1835875452: ('Profession', 'read_ru_bdirect_overkings_dto_items_Profession', 'write_ru_bdirect_overkings_dto_items_Profession'),
    1498070626: ('ProfileGiftSenderVisibility', 'read_ru_bdirect_overkings_dto_items_ProfileGiftSenderVisibility', 'write_ru_bdirect_overkings_dto_items_ProfileGiftSenderVisibility'),
    985461199: ('ProfileGiftType', 'read_ru_bdirect_overkings_dto_items_ProfileGiftType', 'write_ru_bdirect_overkings_dto_items_ProfileGiftType'),
    1558935279: ('SharpenerType', 'read_ru_bdirect_overkings_dto_items_SharpenerType', 'write_ru_bdirect_overkings_dto_items_SharpenerType'),
    1475311899: ('MailMessageFlag', 'read_ru_bdirect_overkings_dto_mail_MailMessageFlag', 'write_ru_bdirect_overkings_dto_mail_MailMessageFlag'),
    1449628172: ('MailMessageSourceType', 'read_ru_bdirect_overkings_dto_mail_MailMessageSourceType', 'write_ru_bdirect_overkings_dto_mail_MailMessageSourceType'),
    1409037091: ('PremiumAccountDuration', 'read_ru_bdirect_overkings_dto_platinum_PremiumAccountDuration', 'write_ru_bdirect_overkings_dto_platinum_PremiumAccountDuration'),
    607835606: ('AttackPopupKind', 'read_ru_bdirect_overkings_dto_pvp_AttackPopupKind', 'write_ru_bdirect_overkings_dto_pvp_AttackPopupKind'),
    1295572571: ('QuestAction', 'read_ru_bdirect_overkings_dto_quests_QuestAction', 'write_ru_bdirect_overkings_dto_quests_QuestAction'),
    1911830485: ('QuestStatus', 'read_ru_bdirect_overkings_dto_quests_QuestStatus', 'write_ru_bdirect_overkings_dto_quests_QuestStatus'),
    1858239680: ('RewardQuality', 'read_ru_bdirect_overkings_dto_quests_RewardQuality', 'write_ru_bdirect_overkings_dto_quests_RewardQuality'),
    2108407181: ('QuestRarity', 'read_ru_bdirect_overkings_dto_quests_objectives_QuestRarity', 'write_ru_bdirect_overkings_dto_quests_objectives_QuestRarity'),
    1978543352: ('SkirmishObjectiveType', 'read_ru_bdirect_overkings_dto_quests_objectives_SkirmishObjectiveType', 'write_ru_bdirect_overkings_dto_quests_objectives_SkirmishObjectiveType'),
    1553190879: ('RatingSortField', 'read_ru_bdirect_overkings_dto_ratings_RatingSortField', 'write_ru_bdirect_overkings_dto_ratings_RatingSortField'),
    1095282568: ('RatingType', 'read_ru_bdirect_overkings_dto_ratings_RatingType', 'write_ru_bdirect_overkings_dto_ratings_RatingType'),
    1074534112: ('StandingType', 'read_ru_bdirect_overkings_dto_ratings_StandingType', 'write_ru_bdirect_overkings_dto_ratings_StandingType'),
    131192503: ('CharRelationType', 'read_ru_bdirect_overkings_dto_relations_CharRelationType', 'write_ru_bdirect_overkings_dto_relations_CharRelationType'),
    1559188235: ('ClanRelationType', 'read_ru_bdirect_overkings_dto_relations_ClanRelationType', 'write_ru_bdirect_overkings_dto_relations_ClanRelationType'),
    1634590502: ('GiftServiceKind', 'read_ru_bdirect_overkings_dto_services_GiftServiceKind', 'write_ru_bdirect_overkings_dto_services_GiftServiceKind'),
    368316954: ('NPCStatus', 'read_ru_bdirect_overkings_dto_services_NPCStatus', 'write_ru_bdirect_overkings_dto_services_NPCStatus'),
    540103108: ('ResourcePointKind', 'read_ru_bdirect_overkings_dto_services_ResourcePointKind', 'write_ru_bdirect_overkings_dto_services_ResourcePointKind'),
    1121225799: ('ServiceExhaustion', 'read_ru_bdirect_overkings_dto_services_ServiceExhaustion', 'write_ru_bdirect_overkings_dto_services_ServiceExhaustion'),
    442693165: ('ServiceType', 'read_ru_bdirect_overkings_dto_services_ServiceType', 'write_ru_bdirect_overkings_dto_services_ServiceType'),
    626118109: ('ShopCurrency', 'read_ru_bdirect_overkings_dto_shop_ShopCurrency', 'write_ru_bdirect_overkings_dto_shop_ShopCurrency'),
    2028948121: ('ShopKind', 'read_ru_bdirect_overkings_dto_shop_ShopKind', 'write_ru_bdirect_overkings_dto_shop_ShopKind'),
    634148456: ('AccountSecurityResult', 'read_ru_bdirect_overkings_dto_site_AccountSecurityResult', 'write_ru_bdirect_overkings_dto_site_AccountSecurityResult'),
    525722544: ('SiteAuthResultStatus', 'read_ru_bdirect_overkings_dto_site_SiteAuthResultStatus', 'write_ru_bdirect_overkings_dto_site_SiteAuthResultStatus'),
    630025643: ('Sex', 'read_ru_bdirect_overkings_dto_social_Sex', 'write_ru_bdirect_overkings_dto_social_Sex'),
    566878520: ('AbilityBonusActivator', 'read_ru_bdirect_overkings_dto_stats_AbilityBonusActivator', 'write_ru_bdirect_overkings_dto_stats_AbilityBonusActivator'),
    1886045644: ('AbilityBonusCatalyst', 'read_ru_bdirect_overkings_dto_stats_AbilityBonusCatalyst', 'write_ru_bdirect_overkings_dto_stats_AbilityBonusCatalyst'),
    395664272: ('BonusItemKind', 'read_ru_bdirect_overkings_dto_stats_BonusItemKind', 'write_ru_bdirect_overkings_dto_stats_BonusItemKind'),
    1334911490: ('DamageType', 'read_ru_bdirect_overkings_dto_stats_DamageType', 'write_ru_bdirect_overkings_dto_stats_DamageType'),
    595973238: ('ProcExecutionType', 'read_ru_bdirect_overkings_dto_stats_ProcExecutionType', 'write_ru_bdirect_overkings_dto_stats_ProcExecutionType'),
    1764580434: ('ProcStat', 'read_ru_bdirect_overkings_dto_stats_ProcStat', 'write_ru_bdirect_overkings_dto_stats_ProcStat'),
    569676110: ('StatClass', 'read_ru_bdirect_overkings_dto_stats_StatClass', 'write_ru_bdirect_overkings_dto_stats_StatClass'),
    1546450562: ('StatFirstName', 'read_ru_bdirect_overkings_dto_stats_StatFirstName', 'write_ru_bdirect_overkings_dto_stats_StatFirstName'),
    211205100: ('StatOperator', 'read_ru_bdirect_overkings_dto_stats_StatOperator', 'write_ru_bdirect_overkings_dto_stats_StatOperator'),
    1558483008: ('StatSubName', 'read_ru_bdirect_overkings_dto_stats_StatSubName', 'write_ru_bdirect_overkings_dto_stats_StatSubName'),
    1699271301: ('StatTag', 'read_ru_bdirect_overkings_dto_stats_StatTag', 'write_ru_bdirect_overkings_dto_stats_StatTag'),
    1059132317: ('StatType', 'read_ru_bdirect_overkings_dto_stats_StatType', 'write_ru_bdirect_overkings_dto_stats_StatType'),
    596588164: ('EnterServiceResult', 'read_ru_bdirect_overkings_dto_system_EnterServiceResult', 'write_ru_bdirect_overkings_dto_system_EnterServiceResult'),
    252944628: ('TemplateTextValueType', 'read_ru_bdirect_overkings_dto_text_TemplateTextValueType', 'write_ru_bdirect_overkings_dto_text_TemplateTextValueType'),
    1215202199: ('League', 'read_ru_bdirect_overkings_dto_tournament_League', 'write_ru_bdirect_overkings_dto_tournament_League'),
    2009416104: ('TournamentStanding', 'read_ru_bdirect_overkings_dto_tournament_TournamentStanding', 'write_ru_bdirect_overkings_dto_tournament_TournamentStanding'),
    759930935: ('TournamentTeamType', 'read_ru_bdirect_overkings_dto_tournament_TournamentTeamType', 'write_ru_bdirect_overkings_dto_tournament_TournamentTeamType'),
    501755867: ('TradeCancelType', 'read_ru_bdirect_overkings_dto_trade_TradeCancelType', 'write_ru_bdirect_overkings_dto_trade_TradeCancelType'),
    421766757: ('TradeCommitResult', 'read_ru_bdirect_overkings_dto_trade_TradeCommitResult', 'write_ru_bdirect_overkings_dto_trade_TradeCommitResult'),
    426318796: ('TradePrepareResult', 'read_ru_bdirect_overkings_dto_trade_TradePrepareResult', 'write_ru_bdirect_overkings_dto_trade_TradePrepareResult'),
}
CODE_BY_NAME = {v[0]: k for k, v in OPCODES.items()}


class Serial(BaseSerial):
    OPCODES = OPCODES
    CODE_BY_NAME = CODE_BY_NAME

    def read_lmbrd_commands_CommandFailedReply(self, o, b):
        o['exceptionClass'] = b.readString()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['stackTrace'] = b.readString()
        return o

    def read_lmbrd_commands_ServiceCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_lmbrd_commands_ServiceReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_lmbrd_core_ServiceId(self, o, b):
        if b.readByte() == 1:
            o['id'] = b.readLong()
        o['type'] = enum_('ServiceType', b.readInt())
        return o

    def read_lmbrd_zn_cluster_dto_SequencedPacketImpl(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_lmbrd_zn_serial_UUID(self, o, b):
        o['clockSeqAndNode'] = b.readLong()
        o['time'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_CommandExecutedReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_CommandExecutedTimedReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['replyTimestamp'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_CommandSuccessReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['success'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_CommandSuccessTimedReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['replyTimestamp'] = b.readLong()
        o['seqId'] = b.readInt()
        o['success'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_account_AbstractLoginCommand(self, o, b):
        o['locale'] = b.readString()
        o['seqId'] = b.readInt()
        o['serialsVersion'] = b.readLong()
        o['timeZoneOffset'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_account_ApplySecurityCodeCommand(self, o, b):
        o['authToken'] = self.read_ru_bdirect_overkings_dto_site_AuthToken({'_t': 'AuthToken'},b)
        o['code'] = b.readString()
        o['k1'] = b.readString()
        o['k2'] = b.readString()
        o['login'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_account_ApplySecurityCodeReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['result'] = enum_('AccountSecurityResult', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_account_ExternalFriendOnlineNotify(self, o, b):
        o['externalId'] = b.readString()
        o['online'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_account_ExternalFriendsStateNotify(self, o, b):
        _loc3_ = b.readInt()
        o['onlineExternalIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['onlineExternalIds'][_loc4_] = b.readString()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_account_GetNewAuthTokenCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_account_GetNewAuthTokenReply(self, o, b):
        o['authToken'] = self.read_ru_bdirect_overkings_dto_site_AuthToken({'_t': 'AuthToken'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_account_GetRegisteredCharactersCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_account_LoginAccountInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['accountId'] = b.readLong()
        _loc3_ = b.readInt()
        o['characters'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['characters'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_CharacterInfo({'_t': 'CharacterInfo'},b)
            _loc4_ += 1
        o['clusterId'] = enum_('ClusterId', b.readByte())
        _loc3_ = b.readInt()
        o['configs'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['configs'][_loc4_] = self.read_ru_bdirect_overkings_dto_system_ClientConfig({'_t': 'ClientConfig'},b)
            _loc4_ += 1
        o['dealershipEnabled'] = b.readByte() == 1
        o['onlineCount'] = b.readInt()
        _loc3_ = b.readInt()
        o['permissions'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['permissions'][_loc4_] = enum_('AccountPermission', b.readInt())
            _loc4_ += 1
        o['serialsVersion'] = b.readLong()
        o['serverTime'] = b.readLong()
        o['smsId'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_account_LoginCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['authToken'] = self.read_ru_bdirect_overkings_dto_site_AuthToken({'_t': 'AuthToken'},b)
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['externalFriendIds'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['externalFriendIds'][_loc4_] = b.readString()
                _loc4_ += 1
        o['k1'] = b.readString()
        o['k2'] = b.readString()
        o['locale'] = b.readString()
        o['login'] = b.readString()
        o['seqId'] = b.readInt()
        o['serialsVersion'] = b.readLong()
        o['timeZoneOffset'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_account_LoginReply(self, o, b):
        if b.readByte() == 1:
            o['loginInfo'] = self.read_ru_bdirect_overkings_cmd_account_LoginAccountInfo({'_t': 'LoginAccountInfo'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['status'] = enum_('SiteAuthResultStatus', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_account_SetConnectionInfo(self, o, b):
        o['connectionType'] = b.readInt()
        o['ip'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_admin_ChangeSocialEnabledCommand(self, o, b):
        o['charId'] = b.readLong()
        o['enable'] = b.readByte() == 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_admin_CleanupSocialCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_admin_ReportCharacterCommand(self, o, b):
        o['channelLocator'] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        if b.readByte() == 1:
            o['dampAction'] = self.read_ru_bdirect_overkings_dto_admin_DampAction({'_t': 'DampAction'},b)
        if b.readByte() == 1:
            o['mailMessageId'] = b.readLong()
        o['negative'] = b.readByte() == 1
        o['reason'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_admin_UndampCharacterCommand(self, o, b):
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_EnterRegionNotify(self, o, b):
        o['currentMapNode'] = b.readInt()
        o['dangerousRegion'] = b.readByte() == 1
        if b.readByte() == 1:
            o['map'] = self.read_ru_bdirect_overkings_dto_advmap_AdvMap({'_t': 'AdvMap'},b)
        o['pillageRegion'] = b.readByte() == 1
        o['regionName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_EnterWorldCommand(self, o, b):
        o['asCommonPlayer'] = b.readByte() == 1
        o['characterId'] = b.readLong()
        o['clientType'] = enum_('ClientType', b.readInt())
        o['clientVersion'] = b.readInt()
        o['debugPlayer'] = b.readByte() == 1
        o['k1'] = b.readString()
        o['k2'] = b.readString()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['trialParams'] = self.read_ru_bdirect_overkings_cmd_advmap_EnterWorldCommandTrialParams({'_t': 'EnterWorldCommandTrialParams'},b)
        return o

    def read_ru_bdirect_overkings_cmd_advmap_EnterWorldCommandTrialParams(self, o, b):
        o['trialServiceId'] = b.readInt()
        o['userId'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_EnterWorldReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['activeCooldowns'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['activeCooldowns'][_loc4_] = self.read_ru_bdirect_overkings_cmd_itemizer_CooldownInfo({'_t': 'CooldownInfo'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['activeFriendsCount'] = b.readInt()
        o['activeQuests'] = self.read_ru_bdirect_overkings_cmd_quests_QuestsListReply({'_t': 'QuestsListReply'},b)
        if b.readByte() == 1:
            o['activeServiceInfo'] = self.read_ru_bdirect_overkings_dto_services_ServiceInfo({'_t': 'ServiceInfo'},b)
        o['authToken'] = b.readString()
        _loc3_ = b.readInt()
        o['autoConsumePrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['autoConsumePrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['awardedClans'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['awardedClans'][_loc4_] = self.read_ru_bdirect_overkings_dto_clans_ClanAwardOwner({'_t': 'ClanAwardOwner'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['backgroundProfileGift'] = self.read_ru_bdirect_overkings_dto_chars_BackgroundProfileGiftDto({'_t': 'BackgroundProfileGiftDto'},b)
        o['balance'] = self.read_ru_bdirect_overkings_dto_chars_CharacterBalance({'_t': 'CharacterBalance'},b)
        o['bottlesAutoUse'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['characterStatMultipliers'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['characterStatMultipliers'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_CharacterStatMultiplier({'_t': 'CharacterStatMultiplier'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['charactersAwaitingDeletion'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['charactersAwaitingDeletion'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_CharacterAwaitingDeletion({'_t': 'CharacterAwaitingDeletion'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['clanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanMemberInfo({'_t': 'ClanMemberInfo'},b)
        if b.readByte() == 1:
            o['clanRelations'] = self.read_ru_bdirect_overkings_dto_relations_ClanRelations({'_t': 'ClanRelations'},b)
        _loc3_ = b.readInt()
        o['configs'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['configs'][_loc4_] = self.read_ru_bdirect_overkings_dto_system_ClientConfig({'_t': 'ClientConfig'},b)
            _loc4_ += 1
        o['currentTime'] = b.readLong()
        o['dailyLoginBonusNextGiftDelay'] = b.readLong()
        o['experienceGrowthDisabled'] = b.readByte() == 1
        o['gameConfig'] = self.read_ru_bdirect_overkings_dto_system_ClientGameConfig({'_t': 'ClientGameConfig'},b)
        if b.readByte() == 1:
            o['group'] = self.read_ru_bdirect_overkings_dto_chars_GroupInfo({'_t': 'GroupInfo'},b)
        o['hasUnreadMessages'] = b.readByte() == 1
        o['hasUnseenGifts'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['interactionRestrictions'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['interactionRestrictions'][_loc4_] = self.read_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionDto({'_t': 'InteractionsRestrictionDto'},b)
            _loc4_ += 1
        o['inventoryState'] = self.read_ru_bdirect_overkings_dto_items_InventoryState({'_t': 'InventoryState'},b)
        if b.readByte() == 1:
            o['juniorCharacter'] = self.read_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterConfigDto({'_t': 'JuniorCharacterConfigDto'},b)
        o['maxCraftPoints'] = b.readInt()
        o['maxProfessionSkillPerLevel'] = b.readInt()
        o['premiumAccountTimeLeft'] = b.readLong()
        _loc3_ = b.readInt()
        o['professionSkills'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['professionSkills'][_loc4_] = b.readInt()
            _loc4_ += 1
        o['quickPanelConfig'] = self.read_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig({'_t': 'QuickPanelConfig'},b)
        _loc3_ = b.readInt()
        o['relatedCharacters'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['relatedCharacters'][_loc4_] = self.read_ru_bdirect_overkings_dto_relations_RelatedCharacter({'_t': 'RelatedCharacter'},b)
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['timeTillDealerExpiration'] = b.readLong()
        o['useAchieves'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetNPCStatusesCommand(self, o, b):
        o['locationId'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetNPCStatusesReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['npcStatuses'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['npcStatuses'][_loc4_] = enum_('NPCStatus', b.readInt())
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePoints'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePoints'][_loc4_] = b.readString()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetPortalInfoCommand(self, o, b):
        o['nodeId'] = b.readInt()
        o['portalServiceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetPortalInfoReply(self, o, b):
        o['dangerous'] = b.readByte() == 1
        o['maxLevel'] = b.readInt()
        o['minLevel'] = b.readInt()
        o['pillage'] = b.readByte() == 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetServiceInfo(self, o, b):
        _loc3_ = b.readInt()
        o['activeQuests'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['activeQuests'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        o['servicePoint'] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetServiceInfoReply(self, o, b):
        if b.readByte() == 1:
            o['castleState'] = self.read_ru_bdirect_overkings_dto_advmap_CastleStateDto({'_t': 'CastleStateDto'},b)
        o['enabled'] = b.readByte() == 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        _loc3_ = b.readInt()
        o['services'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['services'][_loc4_] = self.read_ru_bdirect_overkings_dto_ServiceBanner({'_t': 'ServiceBanner'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetTeleportableServicesCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetTeleportableServicesReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePoints'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePoints'][_loc4_] = self.read_ru_bdirect_overkings_dto_advmap_AdvMapServicePointInfo({'_t': 'AdvMapServicePointInfo'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetTurnPointsConsumptionCommand(self, o, b):
        o['pathLength'] = b.readDouble()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_GetTurnPointsConsumptionReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['turnPoints'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_LocationLevelInvalidNotify(self, o, b):
        o['locatoinId'] = b.readInt()
        o['maxLevel'] = b.readInt()
        o['minLevel'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_MapLoadedCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_MovementCommand(self, o, b):
        _loc3_ = b.readInt()
        o['path'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['path'][_loc4_] = b.readInt()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_MovementReply(self, o, b):
        o['movementTime'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_SetCurrentNodeNotify(self, o, b):
        o['currentMapNode'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_StopMovementCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_advmap_UpdateTurnPointsNotify(self, o, b):
        o['maxTurnPoints'] = b.readDouble()
        o['turnPoints'] = b.readDouble()
        return o

    def read_ru_bdirect_overkings_cmd_auction_AuctionSearchCommand(self, o, b):
        o['pageId'] = b.readInt()
        o['query'] = self.read_ru_bdirect_overkings_dto_auction_AuctionQuery({'_t': 'AuctionQuery'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_auction_AuctionSearchReply(self, o, b):
        _loc3_ = b.readInt()
        o['lots'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['lots'][_loc4_] = self.read_ru_bdirect_overkings_dto_auction_AuctionLot({'_t': 'AuctionLot'},b)
            _loc4_ += 1
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['replyTimestamp'] = b.readLong()
        o['seqId'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_auction_CreateBidCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['pageId'] = b.readInt()
        o['query'] = self.read_ru_bdirect_overkings_dto_auction_AuctionQuery({'_t': 'AuctionQuery'},b)
        o['seqId'] = b.readInt()
        o['value'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_auction_CreateLotCommand(self, o, b):
        if b.readByte() == 1:
            o['buyOutPrice'] = b.readLong()
        o['itemId'] = b.readLong()
        o['query'] = self.read_ru_bdirect_overkings_dto_auction_AuctionQuery({'_t': 'AuctionQuery'},b)
        o['seqId'] = b.readInt()
        o['startPrice'] = b.readLong()
        o['time'] = enum_('AuctionLotTime', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_auction_GetCreateLotPriceCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_auction_GetCreateLotPriceReply(self, o, b):
        _loc3_ = b.readInt()
        o['prices'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['prices'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_auction_LotCanceledNotify(self, o, b):
        o['item'] = self.read_ru_bdirect_overkings_dto_items_ItemInstance({'_t': 'ItemInstance'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_auction_LotExpiredNotify(self, o, b):
        o['item'] = self.read_ru_bdirect_overkings_dto_items_ItemInstance({'_t': 'ItemInstance'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_auction_LotOperationCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['query'] = self.read_ru_bdirect_overkings_dto_auction_AuctionQuery({'_t': 'AuctionQuery'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_auction_LotOperationReply(self, o, b):
        _loc3_ = b.readInt()
        o['lots'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['lots'][_loc4_] = self.read_ru_bdirect_overkings_dto_auction_AuctionLot({'_t': 'AuctionLot'},b)
            _loc4_ += 1
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['replyTimestamp'] = b.readLong()
        o['result'] = b.readByte() == 1
        o['seqId'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_auction_LotSoldNotify(self, o, b):
        o['item'] = self.read_ru_bdirect_overkings_dto_items_ItemInstance({'_t': 'ItemInstance'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_auction_LotWonNotify(self, o, b):
        o['item'] = self.read_ru_bdirect_overkings_dto_items_ItemInstance({'_t': 'ItemInstance'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_auction_OutbiddedNotify(self, o, b):
        o['item'] = self.read_ru_bdirect_overkings_dto_items_ItemInstance({'_t': 'ItemInstance'},b)
        if b.readByte() == 1:
            o['minNextBid'] = b.readLong()
        o['newBid'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_auction_RemoveLotCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['query'] = self.read_ru_bdirect_overkings_dto_auction_AuctionQuery({'_t': 'AuctionQuery'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_bank_BuyBankSlotCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_bank_BuyBankSlotReply(self, o, b):
        if b.readByte() == 1:
            o['nextSlotPrice'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_bank_MoveSharedBankItemCommand(self, o, b):
        o['bagId'] = b.readLong()
        o['bagOrder'] = b.readByte()
        o['count'] = b.readInt()
        o['findBestSlot'] = b.readByte() == 1
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = b.readByte()
        return o

    def read_ru_bdirect_overkings_cmd_bank_castle_BuyCastleBankSlotCommand(self, o, b):
        o['expectedPrice'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_bank_castle_CastleBankChangedNotify(self, o, b):
        o['diff'] = self.read_ru_bdirect_overkings_dto_bank_SharedBankDiff({'_t': 'SharedBankDiff'},b)
        return o

    def read_ru_bdirect_overkings_cmd_bank_castle_GetCastleBankStateCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_bank_castle_GetCastleBankStateReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['state'] = self.read_ru_bdirect_overkings_dto_bank_BankState({'_t': 'BankState'},b)
        return o

    def read_ru_bdirect_overkings_cmd_bank_castle_MoveCastleBankItemCommand(self, o, b):
        o['bagId'] = b.readLong()
        o['bagOrder'] = b.readByte()
        o['count'] = b.readInt()
        o['findBestSlot'] = b.readByte() == 1
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = b.readByte()
        return o

    def read_ru_bdirect_overkings_cmd_bank_castle_TransferMoneyToCastleBankCommand(self, o, b):
        o['amount'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_bank_clan_ClanBankChangedNotify(self, o, b):
        o['diff'] = self.read_ru_bdirect_overkings_dto_bank_SharedBankDiff({'_t': 'SharedBankDiff'},b)
        return o

    def read_ru_bdirect_overkings_cmd_bank_clan_GetClanBankStateCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_bank_clan_GetClanBankStateReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['state'] = self.read_ru_bdirect_overkings_dto_bank_BankState({'_t': 'BankState'},b)
        return o

    def read_ru_bdirect_overkings_cmd_bank_clan_MoveClanBankItemCommand(self, o, b):
        o['bagId'] = b.readLong()
        o['bagOrder'] = b.readByte()
        o['count'] = b.readInt()
        o['findBestSlot'] = b.readByte() == 1
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = b.readByte()
        return o

    def read_ru_bdirect_overkings_cmd_bank_clan_TransferMoneyToClanBankCommand(self, o, b):
        o['amount'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_AbilityTerminateNotify(self, o, b):
        o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        o['effectName'] = enum_('StatFirstName', b.readInt())
        o['timeLeft'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_AttackAllyCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['targetId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAbilityTear(self, o, b):
        _loc3_ = b.readInt()
        o['abilities'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['abilities'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldAbilityInfo({'_t': 'BattlefieldAbilityInfo'},b)
            _loc4_ += 1
        o['unitId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAbilityUpdate(self, o, b):
        o['condition'] = b.readInt()
        o['type'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirCreateNotify(self, o, b):
        o['abilityType'] = enum_('StatFirstName', b.readInt())
        o['airObject'] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldAirObject({'_t': 'BattlefieldAirObject'},b)
        o['t'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirDeleteNotify(self, o, b):
        o['deathX'] = b.readInt()
        o['deathY'] = b.readInt()
        o['id'] = b.readInt()
        o['t'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirUpdateNotify(self, o, b):
        o['airObject'] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldAirObject({'_t': 'BattlefieldAirObject'},b)
        o['t'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldBagCommand(self, o, b):
        _loc3_ = b.readInt()
        o['bags'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['bags'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldBag({'_t': 'BattlefieldBag'},b)
            _loc4_ += 1
        o['command'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldBossDropLockedNotify(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldCloseNotify(self, o, b):
        o['closeDelay'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldConsumeNotify(self, o, b):
        o['count'] = b.readInt()
        o['itemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldDeathNotify(self, o, b):
        if b.readByte() == 1:
            o['instantRespawnPrice'] = b.readLong()
        o['manualRespawn'] = b.readByte() == 1
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['respawnDelay'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldDraw(self, o, b):
        o['draw'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['lines'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['lines'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_FlashLine({'_t': 'FlashLine'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldExitSpectatorCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetBuffsCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetBuffsReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['bonusInfo'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['bonusInfo'][_loc4_] = self.read_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo({'_t': 'BuffInfo'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['buffInfo'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['buffInfo'][_loc4_] = self.read_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo({'_t': 'BuffInfo'},b)
                _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetCharStateReply(self, o, b):
        o['charId'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldGroundObjectNotify(self, o, b):
        o['create'] = b.readByte() == 1
        o['duration'] = b.readInt()
        o['object'] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObject({'_t': 'BattlefieldGroundObject'},b)
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinCompleteCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinNotify(self, o, b):
        o['focused'] = b.readByte() == 1
        o['joinType'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['sourceId'] = b.readLong()
        o['unit'] = self.read_ru_bdirect_overkings_dto_battlefield_BFUnit({'_t': 'BFUnit'},b)
        o['warstate'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['bags'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['bags'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldBag({'_t': 'BattlefieldBag'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['battlefieldPlayers'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['battlefieldPlayers'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_BriefPlayerInfo({'_t': 'BriefPlayerInfo'},b)
            _loc4_ += 1
        o['bindService'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        _loc3_ = b.readInt()
        o['characters'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['characters'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_CharacterWithAbilities({'_t': 'CharacterWithAbilities'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['corpses'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['corpses'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse({'_t': 'BattlefieldCorpse'},b)
            _loc4_ += 1
        o['difficultyLevel'] = enum_('DifficultyLevel', b.readInt())
        o['directVisibilitySortOrder'] = b.readByte() == 1
        o['focusState'] = self.read_ru_bdirect_overkings_dto_battlefield_FocusState({'_t': 'FocusState'},b)
        _loc3_ = b.readInt()
        o['groundObjects'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['groundObjects'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObject({'_t': 'BattlefieldGroundObject'},b)
            _loc4_ += 1
        o['iam'] = self.read_ru_bdirect_overkings_dto_battlefield_BFUnit({'_t': 'BFUnit'},b)
        o['instanceId'] = b.readLong()
        o['kind'] = enum_('BattlefieldKind', b.readInt())
        if b.readByte() == 1:
            o['myCorpse'] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse({'_t': 'BattlefieldCorpse'},b)
        _loc3_ = b.readInt()
        o['obstacles'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['obstacles'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_Obstacle({'_t': 'Obstacle'},b)
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['spectator'] = b.readByte() == 1
        o['useJuniorConfig'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldLeaveNotify(self, o, b):
        o['fade'] = b.readByte() == 1
        if b.readByte() == 1:
            o['killAbilityName'] = enum_('StatFirstName', b.readInt())
        o['leaveType'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['unitId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldLeaveReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerEnteredNotify(self, o, b):
        o['character'] = self.read_ru_bdirect_overkings_dto_battlefield_CharacterWithAbilities({'_t': 'CharacterWithAbilities'},b)
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerLeaveNotify(self, o, b):
        o['charId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerUpdateNotify(self, o, b):
        o['playerInfo'] = self.read_ru_bdirect_overkings_dto_battlefield_BriefPlayerInfo({'_t': 'BriefPlayerInfo'},b)
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldRespawnNotify(self, o, b):
        o['iam'] = self.read_ru_bdirect_overkings_dto_battlefield_BFUnit({'_t': 'BFUnit'},b)
        o['wasKilled'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldStatusPointsLockedNotify(self, o, b):
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['tooEasyWin'] = b.readByte() == 1
        o['tooLargeLevelDifference'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldTouchCommand(self, o, b):
        o['id'] = b.readInt()
        o['seqId'] = b.readInt()
        o['type'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldUpdateCorpse(self, o, b):
        o['action'] = b.readInt()
        o['corpse'] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse({'_t': 'BattlefieldCorpse'},b)
        if b.readByte() == 1:
            o['explodeAbilityName'] = enum_('StatFirstName', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BattlefieldWarStateNotify(self, o, b):
        o['pvpOn'] = b.readByte() == 1
        o['warState'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BossHitbarStateNotify(self, o, b):
        o['currentPoints'] = b.readInt()
        o['maxPoints'] = b.readInt()
        o['show'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BossPhaseNotify(self, o, b):
        o['kind'] = enum_('BossPhaseKind', b.readInt())
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['on'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_BoundedMicrogameNotify(self, o, b):
        o['maxValue'] = b.readInt()
        o['microgameStatName'] = enum_('StatFirstName', b.readInt())
        o['value'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ChangeCooldownTimeNotify(self, o, b):
        o['multiplier'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ChangeFocusCommand(self, o, b):
        o['focus'] = enum_('UnitFocus', b.readInt())
        o['seqId'] = b.readInt()
        o['targetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ChangeRelationNotify(self, o, b):
        o['relation'] = enum_('UnitRelation', b.readInt())
        if b.readByte() == 1:
            o['targetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_DifficultyAccessNotify(self, o, b):
        o['difficultyLevel'] = enum_('DifficultyLevel', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_DifficultyActivatedNotify(self, o, b):
        o['difficultyLevel'] = enum_('DifficultyLevel', b.readInt())
        o['serviceName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_DropProbabilityChangedNotify(self, o, b):
        o['playerName'] = b.readString()
        o['totallyAbsent'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_DropReducedNotify(self, o, b):
        o['cause'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_DuelScoreNotify(self, o, b):
        o['enemyScore'] = b.readInt()
        o['yourScore'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_DuelTerminateNotify(self, o, b):
        o['timeLeft'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_DuelTimeNotify(self, o, b):
        o['actionType'] = b.readInt()
        o['time'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_DuelWinNotify(self, o, b):
        o['group'] = b.readByte() == 1
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['result'] = enum_('DuelResult', b.readInt())
        o['technical'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ExpGrowthStoppedNotify(self, o, b):
        if b.readByte() == 1:
            o['playerName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_FocusStateNotify(self, o, b):
        o['state'] = self.read_ru_bdirect_overkings_dto_battlefield_FocusState({'_t': 'FocusState'},b)
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_HateClassNotify(self, o, b):
        o['charClass'] = enum_('CharClass', b.readInt())
        o['kind'] = enum_('BossPhaseKind', b.readInt())
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['on'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_HitPointsNotify(self, o, b):
        if b.readByte() == 1:
            o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        o['currentPoints'] = b.readInt()
        o['maxPoints'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['sourceId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_InstantRespawnCommand(self, o, b):
        o['battlefieldKind'] = enum_('BattlefieldKind', b.readInt())
        o['money'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_InvalidPairedSurviveGroupNotify(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_LootAllyCommand(self, o, b):
        o['corpseId'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_LootingBetRequest(self, o, b):
        if b.readByte() == 1:
            o['index'] = b.readInt()
        o['requestedBet'] = enum_('LootingBet', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_LootingBetResult(self, o, b):
        o['bet'] = enum_('LootingBet', b.readInt())
        o['name'] = b.readString()
        o['roll'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_LootingFinishedCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_LootingResultNotify(self, o, b):
        _loc3_ = b.readInt()
        o['bets'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['bets'][_loc4_] = self.read_ru_bdirect_overkings_cmd_battlefield_LootingBetResult({'_t': 'LootingBetResult'},b)
            _loc4_ += 1
        o['item'] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['winnerId'] = b.readLong()
        o['winnerName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_LootingStateNotify(self, o, b):
        o['command'] = b.readInt()
        o['corpseId'] = b.readLong()
        if b.readByte() == 1:
            o['states'] = self.readMap(b)
        o['timeElapsed'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_MageMicrogameNotify(self, o, b):
        o['earthEnergy'] = b.readInt()
        o['maxValue'] = b.readInt()
        o['microgameStatName'] = enum_('StatFirstName', b.readInt())
        o['skyEnergy'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_MoveAllyCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_MoveCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_PlayerEnteredNotify(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['allies'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['allies'][_loc4_] = b.readString()
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['enemies'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['enemies'][_loc4_] = b.readString()
                _loc4_ += 1
        o['enemy'] = b.readByte() == 1
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['playerName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_PlayerSwallowedNotify(self, o, b):
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['targetId'] = b.readLong()
        o['targetName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_PoisonStateNotify(self, o, b):
        o['damagedByPoison'] = b.readByte() == 1
        o['killedByPoison'] = b.readByte() == 1
        o['maxPoints'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['roomPoints'] = b.readInt()
        o['selfPoints'] = b.readInt()
        o['showWarningMessage'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_PveFinishedNotify(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ServiceExhaustionNotify(self, o, b):
        o['exhaustion'] = enum_('ServiceExhaustion', b.readInt())
        if b.readByte() == 1:
            o['playerName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_SetTutorialModeCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['turnOn'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_SiegeInfluenceNotify(self, o, b):
        o['influence'] = b.readInt()
        o['maxInfluence'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_SiegeInfoNotify(self, o, b):
        if b.readByte() == 1:
            o['attackerClanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        if b.readByte() == 1:
            o['defenderClanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['influence'] = b.readInt()
        o['maxInfluence'] = b.readInt()
        o['timeLeft'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_SorceressMicrogameNotify2(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['microgameStatName'] = enum_('StatFirstName', b.readInt())
        _loc3_ = b.readInt()
        o['positions'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['positions'][_loc4_] = b.readInt()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['runes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['runes'][_loc4_] = b.readInt()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_TestCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['type'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_TournamentInfluenceNotify(self, o, b):
        o['influence1'] = b.readInt()
        o['influence2'] = b.readInt()
        o['maxInfluence'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_TournamentInfoNotify(self, o, b):
        o['influence1'] = b.readInt()
        o['influence2'] = b.readInt()
        o['maxInfluence'] = b.readInt()
        o['timeLeft'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_TournamentItemsNotify(self, o, b):
        _loc3_ = b.readInt()
        o['items'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['items'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemInstance({'_t': 'ItemInstance'},b)
            _loc4_ += 1
        o['visibleStats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_TracePath(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['debugPoints'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['debugPoints'][_loc4_] = self.read_ru_bdirect_overkings_dto_SerialPoint({'_t': 'SerialPoint'},b)
                _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_TutorialPauseCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_UnitFocusableNotify(self, o, b):
        o['focusable'] = b.readByte() == 1
        o['targetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_UnitStateNotify(self, o, b):
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['sourceId'] = b.readLong()
        o['state'] = self.read_ru_bdirect_overkings_dto_battlefield_UnitState({'_t': 'UnitState'},b)
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_UpdateCharPositionNotify(self, o, b):
        o['battlefieldSpeed'] = b.readInt()
        if b.readByte() == 1:
            o['fadeEffect'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['nodes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['nodes'][_loc4_] = self.read_ru_bdirect_overkings_dto_SerialPathNode({'_t': 'SerialPathNode'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['serverTime'] = b.readLong()
        o['sourceId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_UpdateWarstateNotify(self, o, b):
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['sourceId'] = b.readLong()
        o['warstate'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_VisiblePrototypesNotify(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['itemPrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['itemPrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['sourceId'] = b.readLong()
        if b.readByte() == 1:
            o['suiteItemPrototypeId'] = b.readLong()
        _loc3_ = b.readInt()
        o['visiblePrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['visiblePrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_WaitPlayersNotify(self, o, b):
        o['maxWaitTime'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_AbilityInfoCommand(self, o, b):
        o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_AbilityInfoReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['baseStatNames'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['baseStatNames'][_loc4_] = enum_('StatFirstName', b.readInt())
                _loc4_ += 1
        if b.readByte() == 1:
            o['microgameStats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_AbilityItemStateNotify(self, o, b):
        o['enabled'] = b.readByte() == 1
        if b.readByte() == 1:
            o['isON'] = b.readByte() == 1
        o['itemPrototypeId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_AbilityStateNotify(self, o, b):
        o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        o['enabled'] = b.readByte() == 1
        if b.readByte() == 1:
            o['isON'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo(self, o, b):
        if b.readByte() == 1:
            o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        if b.readByte() == 1:
            o['actionTime'] = b.readLong()
        o['change'] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
        o['creationTime'] = b.readLong()
        o['debuff'] = b.readByte() == 1
        o['flyMessage'] = b.readByte() == 1
        if b.readByte() == 1:
            o['groupName'] = enum_('BuffGroupName', b.readInt())
        o['id'] = b.readLong()
        if b.readByte() == 1:
            o['prototypeId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_BuffNotify(self, o, b):
        o['buff'] = self.read_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo({'_t': 'BuffInfo'},b)
        if b.readByte() == 1:
            o['debugString'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['sourceId'] = b.readLong()
        o['started'] = b.readByte() == 1
        o['targetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_CastAbilityNotify(self, o, b):
        o['abilityType'] = enum_('StatFirstName', b.readInt())
        o['action'] = b.readInt()
        o['castId'] = b.readLong()
        if b.readByte() == 1:
            o['cooldownTime'] = b.readInt()
        if b.readByte() == 1:
            o['itemPrototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['prepareTime'] = b.readInt()
        if b.readByte() == 1:
            o['procInfo'] = self.read_ru_bdirect_overkings_dto_battlefield_ProcAbilityInfo({'_t': 'ProcAbilityInfo'},b)
        o['showInChat'] = b.readByte() == 1
        o['sourceId'] = b.readLong()
        o['t'] = b.readLong()
        if b.readByte() == 1:
            o['targetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_CastAbilityRequest(self, o, b):
        o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        o['forceSelf'] = b.readByte() == 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_CastImmuneNotify(self, o, b):
        o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['sourceId'] = b.readLong()
        o['targetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_ConsumeAbilityRequest(self, o, b):
        o['forceSelf'] = b.readByte() == 1
        o['itemPrototypeId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_DamageNotify(self, o, b):
        o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        o['areaEffect'] = b.readByte() == 1
        o['castId'] = b.readLong()
        o['damage'] = b.readInt()
        o['damageType'] = enum_('DamageType', b.readInt())
        if b.readByte() == 1:
            o['debugString'] = b.readString()
        o['isDot'] = b.readByte() == 1
        o['isHeal'] = b.readByte() == 1
        if b.readByte() == 1:
            o['itemPrototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['procInfo'] = self.read_ru_bdirect_overkings_dto_battlefield_ProcAbilityInfo({'_t': 'ProcAbilityInfo'},b)
        o['resistedDamage'] = b.readInt()
        o['result'] = b.readInt()
        o['sourceId'] = b.readLong()
        o['targetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_DotInfo(self, o, b):
        o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        o['creationTime'] = b.readLong()
        o['id'] = b.readLong()
        o['positive'] = b.readByte() == 1
        if b.readByte() == 1:
            o['prototypeId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_DotNotify(self, o, b):
        o['dot'] = self.read_ru_bdirect_overkings_cmd_battlefield_ability_DotInfo({'_t': 'DotInfo'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['sourceId'] = b.readLong()
        o['started'] = b.readByte() == 1
        o['targetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_battlefield_ability_SpendItemNotify(self, o, b):
        o['itemPrototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['sourceId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_castles_CastleAuctionOutbidNotify(self, o, b):
        o['castle'] = self.read_ru_bdirect_overkings_dto_castles_CastleImmutableDto({'_t': 'CastleImmutableDto'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_castles_CastleBankOverflowNotify(self, o, b):
        o['castle'] = self.read_ru_bdirect_overkings_dto_castles_CastleImmutableDto({'_t': 'CastleImmutableDto'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_castles_CastleNotify(self, o, b):
        o['castle'] = self.read_ru_bdirect_overkings_dto_castles_CastleImmutableDto({'_t': 'CastleImmutableDto'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_castles_CastleSiegeFightStartedNotify(self, o, b):
        o['attacker'] = b.readByte() == 1
        o['castle'] = self.read_ru_bdirect_overkings_dto_castles_CastleImmutableDto({'_t': 'CastleImmutableDto'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_castles_CastleSiegeNotify(self, o, b):
        if b.readByte() == 1:
            o['attacker'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['castle'] = self.read_ru_bdirect_overkings_dto_castles_CastleImmutableDto({'_t': 'CastleImmutableDto'},b)
        if b.readByte() == 1:
            o['defender'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_castles_CastleSiegeResolvedNotify(self, o, b):
        if b.readByte() == 1:
            o['attacker'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['captured'] = b.readByte() == 1
        o['castle'] = self.read_ru_bdirect_overkings_dto_castles_CastleImmutableDto({'_t': 'CastleImmutableDto'},b)
        if b.readByte() == 1:
            o['defender'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_castles_CastleSiegeStartedNotify(self, o, b):
        if b.readByte() == 1:
            o['attacker'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['castle'] = self.read_ru_bdirect_overkings_dto_castles_CastleImmutableDto({'_t': 'CastleImmutableDto'},b)
        if b.readByte() == 1:
            o['defender'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_castles_ResourcePointAuctionCompletedNotify(self, o, b):
        o['attacker'] = b.readByte() == 1
        o['fightDelay'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['resourcePointName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_castles_ResourcePointAuctionOutbidNotify(self, o, b):
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['resourcePointName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_castles_ResourcePointCaptureResolvedNotify(self, o, b):
        o['captured'] = b.readByte() == 1
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['resourcePointBattlefieldId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        o['resourcePointName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_castles_ResourcePointPillageResolvedNotify(self, o, b):
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['pillaged'] = b.readByte() == 1
        o['resourcePointBattlefieldId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        o['resourcePointName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_castles_ResourcePointPillageStartedNotify(self, o, b):
        o['attacker'] = b.readByte() == 1
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['resourcePointName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_CharDeletedNotify(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_CharDeletionCanceledNotify(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_FirstMonsterKillNotify(self, o, b):
        o['monsterPrototypeId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GenerateNameCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GenerateNameReply(self, o, b):
        o['name'] = b.readString()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetBossPointsCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetBossPointsReply(self, o, b):
        if b.readByte() == 1:
            o['bossDropLockedUntil'] = b.readLong()
        o['maximum'] = b.readInt()
        o['points'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetCharacterOperationsCommand(self, o, b):
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetCharacterOperationsReply(self, o, b):
        if b.readByte() == 1:
            o['clanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['dealerBalance'] = b.readLong()
        _loc3_ = b.readInt()
        o['operations'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['operations'][_loc4_] = enum_('CharacterOperation', b.readInt())
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetDealerBalanceCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetDealerBalanceReply(self, o, b):
        o['balance'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetPublicCharacterInfoCommand(self, o, b):
        if b.readByte() == 1:
            o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['charName'] = b.readString()
        o['observing'] = b.readByte() == 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetPublicCharacterInfoReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['backgroundGift'] = self.read_ru_bdirect_overkings_dto_chars_BackgroundProfileGiftDto({'_t': 'BackgroundProfileGiftDto'},b)
        _loc3_ = b.readInt()
        o['buffs'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['buffs'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
            _loc4_ += 1
        o['character'] = self.read_ru_bdirect_overkings_dto_chars_CharacterPublic({'_t': 'CharacterPublic'},b)
        if b.readByte() == 1:
            o['clanMemberInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanMemberInfo({'_t': 'ClanMemberInfo'},b)
        _loc3_ = b.readInt()
        o['equipment'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['equipment'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_BaggedItem({'_t': 'BaggedItem'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['gifts'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['gifts'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_ProfileGiftDto({'_t': 'ProfileGiftDto'},b)
            _loc4_ += 1
        o['progressInfo'] = self.read_ru_bdirect_overkings_dto_chars_CharacterProgressInfo({'_t': 'CharacterProgressInfo'},b)
        o['pvpStats'] = self.read_ru_bdirect_overkings_dto_chars_PvPStats({'_t': 'PvPStats'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['stats'] = self.read_ru_bdirect_overkings_dto_chars_CharacterStatsDto({'_t': 'CharacterStatsDto'},b)
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['tournamentRatings'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['tournamentRatings'][_loc4_] = self.read_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfo({'_t': 'TournamentRatingInfo'},b)
                _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetPvPStatsCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetPvPStatsReply(self, o, b):
        o['progressInfo'] = self.read_ru_bdirect_overkings_dto_chars_CharacterProgressInfo({'_t': 'CharacterProgressInfo'},b)
        o['pvpStats'] = self.read_ru_bdirect_overkings_dto_chars_PvPStats({'_t': 'PvPStats'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['stats'] = self.read_ru_bdirect_overkings_dto_chars_CharacterStatsDto({'_t': 'CharacterStatsDto'},b)
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_GetRegisteredCharactersReply(self, o, b):
        _loc3_ = b.readInt()
        o['characters'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['characters'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_CharacterInfo({'_t': 'CharacterInfo'},b)
            _loc4_ += 1
        o['onlineCount'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_ProfileGiftReceivedNotify(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_ReceivedMoneyTransferNotify(self, o, b):
        o['amount'] = b.readLong()
        o['dealerName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_RegisterCharacterCommand(self, o, b):
        o['clazz'] = enum_('CharClass', b.readInt())
        o['name'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_RegisterCharacterReply(self, o, b):
        o['character'] = self.read_ru_bdirect_overkings_dto_chars_CharacterInfo({'_t': 'CharacterInfo'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_SetAutoConsumeCommand(self, o, b):
        _loc3_ = b.readInt()
        o['autoConsumePrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['autoConsumePrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_SetCostumeCommand(self, o, b):
        if b.readByte() == 1:
            o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_StatsChangeNotify(self, o, b):
        o['stats'] = self.read_ru_bdirect_overkings_dto_chars_CharacterStatsDto({'_t': 'CharacterStatsDto'},b)
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfo(self, o, b):
        o['league'] = enum_('League', b.readByte())
        o['rating'] = b.readInt()
        o['type'] = enum_('TournamentTeamType', b.readByte())
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfos(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_charprofile_TransferMoneyCommand(self, o, b):
        o['amount'] = b.readLong()
        if b.readByte() == 1:
            o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['charName'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chars_GetTooltipCharacterInfoCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chars_GetTooltipCharacterInfoReply(self, o, b):
        o['characterInfo'] = self.read_ru_bdirect_overkings_dto_chars_TooltipCharacterInfo({'_t': 'TooltipCharacterInfo'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chars_achieve_ClanAwardGainedNotify(self, o, b):
        _loc3_ = b.readInt()
        o['awardedClans'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['awardedClans'][_loc4_] = self.read_ru_bdirect_overkings_dto_clans_ClanAwardOwner({'_t': 'ClanAwardOwner'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_chars_achieve_ConcurrentAchieveNotify(self, o, b):
        o['expireTime'] = b.readLong()
        o['group'] = self.read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveGroupDto({'_t': 'ConcurrentAchieveGroupDto'},b)
        o['level'] = b.readInt()
        o['name'] = enum_('ConcurrentAchieveName', b.readInt())
        o['previousLevel'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chars_achieve_EliteAchieveGainedNotify(self, o, b):
        o['characterName'] = b.readString()
        if b.readByte() == 1:
            o['concurrentAchieveName'] = enum_('ConcurrentAchieveName', b.readInt())
        o['level'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['progressAchieveName'] = enum_('ProgressAchieveName', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_chars_achieve_ProgressAchieveDroppedNotify(self, o, b):
        o['achieveName'] = enum_('ProgressAchieveName', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_chars_achieve_ProgressAchieveNotify(self, o, b):
        o['achieve'] = self.read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveDto({'_t': 'ProgressAchieveDto'},b)
        o['group'] = self.read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveGroupDto({'_t': 'ProgressAchieveGroupDto'},b)
        o['level'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chars_events_CharDefendLevelChangedNotify(self, o, b):
        o['dropToDefault'] = b.readByte() == 1
        o['stats'] = self.read_ru_bdirect_overkings_dto_chars_PvPStats({'_t': 'PvPStats'},b)
        return o

    def read_ru_bdirect_overkings_cmd_chars_events_CharEventNotify(self, o, b):
        o['charEvent'] = self.read_ru_bdirect_overkings_dto_chars_events_CharEvent({'_t': 'CharEvent'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_chars_events_CrisisEventNotify(self, o, b):
        o['eventType'] = enum_('CrisisEventType', b.readInt())
        _loc3_ = b.readInt()
        o['ids'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['ids'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['unsubscribable'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_chars_events_FollowedCrisisEventCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chars_events_StopCrisisEventCommand(self, o, b):
        o['eventType'] = enum_('CrisisEventType', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chat_AdminDampNotify(self, o, b):
        if b.readByte() == 1:
            o['channelType'] = enum_('ChannelType2', b.readInt())
        if b.readByte() == 1:
            o['dampLevel'] = enum_('DampLevel', b.readInt())
        if b.readByte() == 1:
            o['dampReason'] = b.readString()
        o['dampRemained'] = b.readLong()
        if b.readByte() == 1:
            o['damperName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_chat_BattlefieldChannelEnterNotify(self, o, b):
        _loc3_ = b.readInt()
        o['users'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['users'][_loc4_] = self.read_ru_bdirect_overkings_dto_chat_ChannelUser({'_t': 'ChannelUser'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_chat_BattlefieldChannelLeaveNotify(self, o, b):
        _loc3_ = b.readInt()
        o['charIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['charIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_chat_ChannelEnterNotify(self, o, b):
        o['channelLocator'] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
        o['user'] = self.read_ru_bdirect_overkings_dto_chat_ChannelUser({'_t': 'ChannelUser'},b)
        return o

    def read_ru_bdirect_overkings_cmd_chat_ChannelLeaveNotify(self, o, b):
        o['channelLocator'] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        return o

    def read_ru_bdirect_overkings_cmd_chat_ChannelStateNotify(self, o, b):
        o['channel'] = self.read_ru_bdirect_overkings_dto_chat_ChatChannelDto({'_t': 'ChatChannelDto'},b)
        return o

    def read_ru_bdirect_overkings_cmd_chat_ChannelUserDampenedNotify(self, o, b):
        o['channelLocator'] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        return o

    def read_ru_bdirect_overkings_cmd_chat_ChannelUserNameChangeNotify(self, o, b):
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        o['newName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_chat_ChannelUserStateChangeNotify(self, o, b):
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        o['info'] = self.read_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo({'_t': 'OnlineCharacterInfo'},b)
        return o

    def read_ru_bdirect_overkings_cmd_chat_ChatMessageNotify(self, o, b):
        o['channelLocator'] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
        o['message'] = self.read_ru_bdirect_overkings_dto_chat_ChatMessage({'_t': 'ChatMessage'},b)
        return o

    def read_ru_bdirect_overkings_cmd_chat_OpenExternalPrivateChannelCommand(self, o, b):
        o['externalAccountId'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chat_OpenPrivateChannelCommand(self, o, b):
        o['charName'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chat_OpenPrivateChannelReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['result'] = enum_('JoinChannelResult', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chat_PlayerDampNotify(self, o, b):
        o['dampRemained'] = b.readLong()
        if b.readByte() == 1:
            o['damperName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_chat_SendMessageCommand(self, o, b):
        o['channelLocator'] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
        o['message'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chat_SendMessageReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['result'] = enum_('SendMessageResult', b.readInt())
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['timeStamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_chat_SubscribeCommand(self, o, b):
        _loc3_ = b.readInt()
        o['locators'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locators'][_loc4_] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chat_SubscribeReply(self, o, b):
        _loc3_ = b.readInt()
        o['badLocators'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['badLocators'][_loc4_] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chat_SwitchHelpSubChannelCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['subId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chat_SwitchSubChannelCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['subId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_chat_UnsubscribeCommand(self, o, b):
        o['channelLocator'] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanChangeMemberRoleCommand(self, o, b):
        o['charId'] = b.readLong()
        o['roleId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanChangeRelationCommand(self, o, b):
        o['relatedClanId'] = b.readLong()
        o['relationType'] = enum_('ClanRelationType', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanDonatePlatinumCommand(self, o, b):
        o['amount'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanEmblemChangeNotify(self, o, b):
        o['emblemId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanGetNextLevelCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanGetNextLevelReply(self, o, b):
        if b.readByte() == 1:
            o['level'] = self.read_ru_bdirect_overkings_dto_clans_ClanLevelDto({'_t': 'ClanLevelDto'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanInvitationCommand(self, o, b):
        if b.readByte() == 1:
            o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['charName'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanInvitationNotify(self, o, b):
        o['clan'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['noInsignia'] = b.readByte() == 1
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['proposalId'] = b.readLong()
        o['proposerId'] = b.readLong()
        o['proposerName'] = b.readString()
        o['timeUntilMayJoin'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanInvitationResponseCommand(self, o, b):
        o['proposalId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = enum_('ProposalResponseType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanInvitationResponseNotify(self, o, b):
        o['inviteeName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['respondedProposalId'] = b.readLong()
        o['success'] = b.readByte() == 1
        o['type'] = enum_('ProposalResponseType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanKickCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanLeaveCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanLevelUpCommand(self, o, b):
        o['expectedNewLevel'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanLevelUpNotify(self, o, b):
        o['isMaxLevel'] = b.readByte() == 1
        o['newLevel'] = b.readInt()
        o['newMaxSize'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanMemberJoinedNotify(self, o, b):
        o['charId'] = b.readLong()
        o['charName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanMemberKickedNotify(self, o, b):
        o['charId'] = b.readLong()
        o['charName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanMemberLeftNotify(self, o, b):
        o['charId'] = b.readLong()
        o['charName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanMemberNotify(self, o, b):
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanMemberRoleChangedNotify(self, o, b):
        o['charId'] = b.readLong()
        o['newRole'] = self.read_ru_bdirect_overkings_dto_clans_ClanRoleDto({'_t': 'ClanRoleDto'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanMemberStateNotify(self, o, b):
        o['clanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanMemberInfo({'_t': 'ClanMemberInfo'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanModifyRoleCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['description'] = b.readString()
        o['name'] = b.readString()
        _loc3_ = b.readInt()
        o['permissions'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['permissions'][_loc4_] = enum_('ClanPermission', b.readInt())
            _loc4_ += 1
        o['roleId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanNameChangedNotify(self, o, b):
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanRelationsChangedNotify(self, o, b):
        o['changes'] = self.read_ru_bdirect_overkings_dto_relations_ClanRelations({'_t': 'ClanRelations'},b)
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanRoleModifiedNotify(self, o, b):
        o['role'] = self.read_ru_bdirect_overkings_dto_clans_ClanRoleDto({'_t': 'ClanRoleDto'},b)
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanStatusChangedNotify(self, o, b):
        o['newValue'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_clan_ClanTransferStatusCommand(self, o, b):
        o['amount'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_GetFullClanInfoCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_GetFullClanInfoReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['diamondTax'] = b.readInt()
        o['diamonds'] = b.readLong()
        o['isMaxLevel'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['members'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['members'][_loc4_] = self.read_ru_bdirect_overkings_dto_clans_ClanMembersListItem({'_t': 'ClanMembersListItem'},b)
            _loc4_ += 1
        o['moneyTax'] = b.readInt()
        _loc3_ = b.readInt()
        o['ownedCastles'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['ownedCastles'][_loc4_] = self.read_ru_bdirect_overkings_dto_castles_CastleLiteDto({'_t': 'CastleLiteDto'},b)
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        _loc3_ = b.readInt()
        o['roles'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['roles'][_loc4_] = self.read_ru_bdirect_overkings_dto_clans_ClanRoleDto({'_t': 'ClanRoleDto'},b)
            _loc4_ += 1
        o['seqId'] = b.readInt()
        o['statusPoints'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_clan_GetPublicClanInfoCommand(self, o, b):
        o['clanId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_GetPublicClanInfoReply(self, o, b):
        if b.readByte() == 1:
            o['clanInfo'] = self.read_ru_bdirect_overkings_dto_clans_PublicClanInfo({'_t': 'PublicClanInfo'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_SetClanTaxesCommand(self, o, b):
        o['diamondPercent'] = b.readInt()
        o['moneyPercent'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_clan_SetPersonalDiamondTaxCommand(self, o, b):
        if b.readByte() == 1:
            o['percents'] = b.readInt()
        o['seqId'] = b.readInt()
        o['targetCharId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_craft_SkillChangedNotify(self, o, b):
        o['newSkill'] = b.readInt()
        o['oldSkill'] = b.readInt()
        o['profession'] = enum_('Profession', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_dailylogin_DailyLoginGiftInfoCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_dailylogin_DailyLoginGiftInfoReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['items'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['items'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
            _loc4_ += 1
        o['nextGiftDelay'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_dailylogin_ReceiveDailyLoginGiftCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_dailylogin_ReceiveDailyLoginGiftReply(self, o, b):
        o['dailyLoginBonusNextGiftDelay'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_duel_DuelInvitationCommand(self, o, b):
        o['group'] = b.readByte() == 1
        o['inviteeId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_duel_DuelInvitationNotify(self, o, b):
        o['group'] = b.readByte() == 1
        o['inviterName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['proposalId'] = b.readLong()
        o['proposerId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseCommand(self, o, b):
        o['proposalId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = enum_('ProposalResponseType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseNotify(self, o, b):
        o['group'] = b.readByte() == 1
        o['inviteeName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['respondedProposalId'] = b.readLong()
        if b.readByte() == 1:
            o['ticket'] = self.read_ru_bdirect_overkings_dto_services_ServiceInstanceId({'_t': 'ServiceInstanceId'},b)
        o['type'] = enum_('ProposalResponseType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['ticket'] = self.read_ru_bdirect_overkings_dto_services_ServiceInstanceId({'_t': 'ServiceInstanceId'},b)
        return o

    def read_ru_bdirect_overkings_cmd_duel_DuelJoinNotify(self, o, b):
        o['ticket'] = self.read_ru_bdirect_overkings_dto_services_ServiceInstanceId({'_t': 'ServiceInstanceId'},b)
        return o

    def read_ru_bdirect_overkings_cmd_error_CommandErrorReply(self, o, b):
        if b.readByte() == 1:
            o['additionalInfo'] = (self.read(b))
        o['code'] = enum_('CommandError', b.readInt())
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['subCode'] = enum_('CommandErrorSubCode', b.readInt())
        o['timestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_error_StringsArray(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['values'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['values'][_loc4_] = b.readString()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_fort_AbstractUpgradeCastleCommand(self, o, b):
        o['expectedLevel'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_fort_CastleFortStateChangedNotify(self, o, b):
        o['state'] = self.read_ru_bdirect_overkings_dto_fort_CastleFortState({'_t': 'CastleFortState'},b)
        return o

    def read_ru_bdirect_overkings_cmd_fort_GetCastleStateCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_fort_GetCastleStateReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['state'] = self.read_ru_bdirect_overkings_dto_fort_CastleFortState({'_t': 'CastleFortState'},b)
        return o

    def read_ru_bdirect_overkings_cmd_fort_SetGuardEnabledCommand(self, o, b):
        o['enabled'] = b.readByte() == 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_fort_UpgradeCastleCommand(self, o, b):
        o['expectedLevel'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_fort_UpgradeCastleGuardCommand(self, o, b):
        o['expectedLevel'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_fort_UpgradeResourcePointCommand(self, o, b):
        o['expectedLevel'] = b.readInt()
        o['resourcePointId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_fort_UpgradeResourceProductivityCommand(self, o, b):
        o['expectedLevel'] = b.readInt()
        o['prototypeId'] = b.readLong()
        o['resourcePointId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_gifts_AbstractGiftCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        return o

    def read_ru_bdirect_overkings_cmd_gifts_ReceiveGiftCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        return o

    def read_ru_bdirect_overkings_cmd_gifts_ViewGiftCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        return o

    def read_ru_bdirect_overkings_cmd_gifts_ViewGiftReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['items'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['items'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
                _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupInvitationCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupInvitationNotify(self, o, b):
        o['difficultyActivated'] = b.readByte() == 1
        o['inviterName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['proposalId'] = b.readLong()
        o['proposerId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupInvitationResponseCommand(self, o, b):
        o['proposalId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = enum_('ProposalResponseType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupInvitationResponseNotify(self, o, b):
        o['inviteeName'] = b.readString()
        o['inviterName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['respondedProposalId'] = b.readLong()
        o['type'] = enum_('ProposalResponseType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupKickCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupKickNotify(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupLeaveCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupMemberBossDropLockedNotify(self, o, b):
        o['charId'] = b.readLong()
        o['untilTime'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupMemberChangedCostumeNotify(self, o, b):
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['costumePrototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupMemberChangedLookNotify(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        _loc3_ = b.readInt()
        o['visiblePrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['visiblePrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupMemberChangedServiceNotify(self, o, b):
        if b.readByte() == 1:
            o['battlefieldKind'] = enum_('BattlefieldKind', b.readInt())
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['servicePoint'] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupMemberJoinedNotify(self, o, b):
        o['member'] = self.read_ru_bdirect_overkings_dto_chars_GroupMember({'_t': 'GroupMember'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupMemberLeftNotify(self, o, b):
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupMemberMovedNotify(self, o, b):
        o['charId'] = b.readLong()
        o['duration'] = b.readLong()
        o['locationId'] = b.readInt()
        o['nodeId'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupMemberPromotedNotify(self, o, b):
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupMemberStateNotify(self, o, b):
        o['group'] = self.read_ru_bdirect_overkings_dto_chars_GroupInfo({'_t': 'GroupInfo'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_group_GroupPromoteCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_interactions_SetInteractionRestrictionCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['restrictions'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['restrictions'][_loc4_] = self.read_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionDto({'_t': 'InteractionsRestrictionDto'},b)
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_AbstractMoveItemsCommand(self, o, b):
        o['bagId'] = b.readLong()
        if b.readByte() == 1:
            o['bagOrder'] = b.readByte()
        o['count'] = b.readInt()
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ContainersDiffNotify(self, o, b):
        o['diff'] = self.read_ru_bdirect_overkings_dto_items_ContainersDiff({'_t': 'ContainersDiff'},b)
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_CooldownInfo(self, o, b):
        if b.readByte() == 1:
            o['abilityName'] = enum_('StatFirstName', b.readInt())
        o['currentTime'] = b.readLong()
        o['duration'] = b.readLong()
        if b.readByte() == 1:
            o['groupId'] = b.readLong()
        if b.readByte() == 1:
            o['itemPrototypeId'] = b.readLong()
        o['paused'] = b.readByte() == 1
        o['startTime'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_CooldownNotify(self, o, b):
        o['cooldownInfo'] = self.read_ru_bdirect_overkings_cmd_itemizer_CooldownInfo({'_t': 'CooldownInfo'},b)
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_DestroyItemCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ElixirActionNotify(self, o, b):
        o['currentTime'] = b.readLong()
        o['duration'] = b.readLong()
        if b.readByte() == 1:
            o['prototypeId'] = b.readLong()
        o['stat'] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
        o['type'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_GetBankStateCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_GetBankStateReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['state'] = self.read_ru_bdirect_overkings_dto_bank_BankState({'_t': 'BankState'},b)
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ItemsGainNotify(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['corpseId'] = b.readLong()
        _loc3_ = b.readInt()
        o['items'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['items'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_MoveItemsCommand(self, o, b):
        o['bagId'] = b.readLong()
        if b.readByte() == 1:
            o['bagOrder'] = b.readByte()
        o['count'] = b.readInt()
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['source'] = enum_('ContainersFamily', b.readInt())
        o['target'] = enum_('ContainersFamily', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_MoveItemsFromMailCommand(self, o, b):
        o['bagId'] = b.readLong()
        if b.readByte() == 1:
            o['bagOrder'] = b.readByte()
        o['count'] = b.readInt()
        o['itemId'] = b.readLong()
        o['messageId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_PreresolveNotify(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemSetGroups'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemSetGroups'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemSetGroup({'_t': 'ItemSetGroup'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemSets'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemSets'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemSet({'_t': 'ItemSet'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['prototypes'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['prototypes'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemPrototype({'_t': 'ItemPrototype'},b)
                _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResolveItemCommand(self, o, b):
        o['bank'] = b.readByte() == 1
        o['containerId'] = b.readLong()
        o['order'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResolveItemPrototypeCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['prototypes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['prototypes'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResolveItemPrototypeReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['prototypes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['prototypes'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemPrototype({'_t': 'ItemPrototype'},b)
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResolveItemReply(self, o, b):
        o['item'] = self.read_ru_bdirect_overkings_dto_items_BaggedItem({'_t': 'BaggedItem'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['itemSets'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['itemSets'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetForGroupCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['charClass'] = enum_('CharClass', b.readInt())
        _loc3_ = b.readInt()
        o['itemGroupIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['itemGroupIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['itemSets'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['itemSets'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemSet({'_t': 'ItemSet'},b)
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResolveResourceImageCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['images'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['images'][_loc4_] = b.readString()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResolveResourceImageReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['replyOn'] = b.readInt()
        _loc3_ = b.readInt()
        o['resources'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['resources'][_loc4_] = self.read_ru_bdirect_overkings_cmd_itemizer_ResourceImageData({'_t': 'ResourceImageData'},b)
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_ResourceImageData(self, o, b):
        o['data'] = self.readByteArray(b)
        return o

    def read_ru_bdirect_overkings_cmd_itemizer_SharpenItemCommand(self, o, b):
        o['bonusSharpener'] = b.readByte() == 1
        o['count'] = b.readInt()
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['sharpenerPrototypeId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_mail_DeleteMessageCommand(self, o, b):
        o['messageId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_mail_GetMailMessagePriceCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['instantDelivery'] = b.readByte() == 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemIds'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemIds'][_loc4_] = b.readLong()
                _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_mail_GetMailMessagePriceReply(self, o, b):
        o['price'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_mail_GetMailMessagesCommand(self, o, b):
        o['pageId'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_mail_GetMailMessagesReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['messages'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['messages'][_loc4_] = self.read_ru_bdirect_overkings_dto_mail_MailMessageLite({'_t': 'MailMessageLite'},b)
            _loc4_ += 1
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_mail_GetMoneyFromMailCommand(self, o, b):
        o['messageId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_mail_MailMessageExpiredNotify(self, o, b):
        o['messageId'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_mail_NewMailMessageNotify(self, o, b):
        o['message'] = self.read_ru_bdirect_overkings_dto_mail_MailMessageLite({'_t': 'MailMessageLite'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_mail_ReadMessageCommand(self, o, b):
        o['messageId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_mail_ReadMessageReply(self, o, b):
        if b.readByte() == 1:
            o['message'] = self.read_ru_bdirect_overkings_dto_mail_MailMessage({'_t': 'MailMessage'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_mail_ReturnMailMessageCommand(self, o, b):
        o['messageId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_mail_SendMailMessageCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['body'] = b.readString()
        o['destCharName'] = b.readString()
        o['instantDelivery'] = b.readByte() == 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemIds'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemIds'][_loc4_] = b.readLong()
                _loc4_ += 1
        o['money'] = b.readLong()
        o['seqId'] = b.readInt()
        o['subject'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_mail_SendMailMessageReply(self, o, b):
        o['deliveryTime'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_BuyPremiumAccountCommand(self, o, b):
        o['duration'] = enum_('PremiumAccountDuration', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_ConvertPlatinumCommand(self, o, b):
        o['amount'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_GetCopperByPlatinumCommand(self, o, b):
        o['platinum'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_GetCopperByPlatinumReply(self, o, b):
        o['money'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_GetPlatinumByCopperCommand(self, o, b):
        o['money'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_GetPlatinumByCopperReply(self, o, b):
        o['platinum'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_GetPlatinumStateCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_PlatinumAddedNotify(self, o, b):
        o['amount'] = b.readInt()
        o['balanceDelta'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_PlatinumOnNextPayNotify(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_platinum_PlatinumOperationReply(self, o, b):
        o['discountsEnabled'] = b.readByte() == 1
        o['platinumBalance'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['replyTimestamp'] = b.readLong()
        o['seqId'] = b.readInt()
        o['success'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_platinum_PlatinumStateReply(self, o, b):
        o['discountsEnabled'] = b.readByte() == 1
        o['platinumBalance'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['replyTimestamp'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_platinum_PremiumAccountTimeChangedNotify(self, o, b):
        o['premiumAccountTimeLeft'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_proposals_ProposalOperationCommand(self, o, b):
        o['proposalId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_proposals_ProposalResponseCommand(self, o, b):
        o['proposalId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = enum_('ProposalResponseType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_proposals_ProposalSentReply(self, o, b):
        o['proposalId'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_proposals_WithdrawProposalCommand(self, o, b):
        o['charId'] = b.readLong()
        o['proposalId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_proposals_WithdrawProposalNotify(self, o, b):
        o['proposalId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AbstractAttackCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['targetCharId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_ActiveServiceChangedNotify(self, o, b):
        if b.readByte() == 1:
            o['serviceInfo'] = self.read_ru_bdirect_overkings_dto_services_ServiceInfo({'_t': 'ServiceInfo'},b)
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AmbushCanceledNotify(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['targetCharNames'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['targetCharNames'][_loc4_] = b.readString()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AmbushCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['targetCharId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AmbushFailedNotify(self, o, b):
        o['byOtherAmbush'] = b.readByte() == 1
        o['targetCharName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AmbushMangerNotify(self, o, b):
        o['charId'] = b.readLong()
        o['charName'] = b.readString()
        o['showMessage'] = b.readByte() == 1
        o['showPopup'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AttackCommand(self, o, b):
        if b.readByte() == 1:
            o['offerId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetCharId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AttackNotify(self, o, b):
        o['attackerId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        o['attackerName'] = b.readString()
        if b.readByte() == 1:
            o['defendLevelChange'] = self.read_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto({'_t': 'DefendLevelChangeDto'},b)
        o['defenderId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        o['defenderName'] = b.readString()
        o['popupKind'] = enum_('AttackPopupKind', b.readInt())
        o['showMessage'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AttackOfferLimitNotify(self, o, b):
        o['timeout'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AttackOfferNotify(self, o, b):
        o['decisionTime'] = b.readLong()
        o['defenderName'] = b.readString()
        o['defenderPower'] = b.readInt()
        o['offerDto'] = self.read_ru_bdirect_overkings_dto_pvp_AttackOfferDto({'_t': 'AttackOfferDto'},b)
        return o

    def read_ru_bdirect_overkings_cmd_pvp_AttackableCharactersChangesNotify(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['changed'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['changed'][_loc4_] = self.read_ru_bdirect_overkings_dto_pvp_AttackableCharacterDto({'_t': 'AttackableCharacterDto'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['removed'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['removed'][_loc4_] = b.readLong()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_pvp_CancelAmbushCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_CancelAttackOfferCommand(self, o, b):
        o['offerId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_IntendAmbushCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['targetCharId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_IntendAmbushReply(self, o, b):
        if b.readByte() == 1:
            o['defendLevelChange'] = self.read_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto({'_t': 'DefendLevelChangeDto'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_IntendAttackCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['targetCharId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_IntendAttackReply(self, o, b):
        if b.readByte() == 1:
            o['defendLevelChange'] = self.read_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto({'_t': 'DefendLevelChangeDto'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_PullOutCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['targetCharId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_RatingDecreaseStartedNotify(self, o, b):
        o['offlineChange'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_pvp_RatingRenewedNotify(self, o, b):
        o['rank'] = b.readInt()
        o['rating'] = b.readDouble()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_RemoveOfferNotify(self, o, b):
        o['offerId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_pvp_TargetedOfferNotify(self, o, b):
        o['decisionTime'] = b.readLong()
        o['offerId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_quests_AbandonQuestCommand(self, o, b):
        o['prototypeId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_quests_AcceptQuestCommand(self, o, b):
        o['prototypeId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_quests_GetInProgressQuestsCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_quests_GetNPCQuestsListCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_quests_QuestsListReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['activeQuests'] = b.readInt()
        o['hasActiveQuests'] = b.readByte() == 1
        o['hasQuestsForLaterLevel'] = b.readByte() == 1
        o['maxQuests'] = b.readInt()
        _loc3_ = b.readInt()
        o['quests'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['quests'][_loc4_] = self.read_ru_bdirect_overkings_dto_quests_QuestsListItem({'_t': 'QuestsListItem'},b)
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_quests_TurnInQuestCommand(self, o, b):
        o['prototypeId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_quickpanel_QuickPanelChangedNotify(self, o, b):
        o['config'] = self.read_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig({'_t': 'QuickPanelConfig'},b)
        return o

    def read_ru_bdirect_overkings_cmd_quickpanel_SetAutoAbilityIndexCommand(self, o, b):
        o['autoAbilityIndex'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_quickpanel_SetBottlesAutoUseCommand(self, o, b):
        o['on'] = b.readByte() == 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_quickpanel_SetBottlesAutoUseNotify(self, o, b):
        o['on'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_quickpanel_SetQuickPanelCommand(self, o, b):
        o['config'] = self.read_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig({'_t': 'QuickPanelConfig'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_ratings_AchieveRatingsQueryReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['entries'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['entries'][_loc4_] = self.read_ru_bdirect_overkings_dto_ratings_CharacterAchieveRatingEntry({'_t': 'CharacterAchieveRatingEntry'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['ownStanding'] = b.readInt()
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_ratings_ArenaRatingsQueryReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['entries'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['entries'][_loc4_] = self.read_ru_bdirect_overkings_dto_ratings_ArenaRatingEntry({'_t': 'ArenaRatingEntry'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['ownStanding'] = b.readInt()
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seasonTimeLeft'] = b.readLong()
        o['seqId'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_ratings_CharacterPvPRatingsQueryReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['entries'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['entries'][_loc4_] = self.read_ru_bdirect_overkings_dto_ratings_CharacterPvPRatingEntry({'_t': 'CharacterPvPRatingEntry'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['ownStanding'] = b.readInt()
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seasonTimeLeft'] = b.readLong()
        o['seqId'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_ratings_ClanAchieveRatingsQueryReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['entries'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['entries'][_loc4_] = self.read_ru_bdirect_overkings_dto_ratings_ClanRatingEntry({'_t': 'ClanRatingEntry'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['ownStanding'] = b.readInt()
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seasonTimeLeft'] = b.readLong()
        o['seqId'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_ratings_RatingsQueryCommand(self, o, b):
        o['pageId'] = b.readInt()
        o['query'] = self.read_ru_bdirect_overkings_dto_ratings_RatingQuery({'_t': 'RatingQuery'},b)
        o['seqId'] = b.readInt()
        o['type'] = enum_('RatingType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_ratings_RatingsQueryReply(self, o, b):
        if b.readByte() == 1:
            o['ownStanding'] = b.readInt()
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_ratings_TournamentRatingQueryReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['entries'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['entries'][_loc4_] = self.read_ru_bdirect_overkings_dto_ratings_CharacterTournamentRatingEntry({'_t': 'CharacterTournamentRatingEntry'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['ownStanding'] = b.readInt()
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_relations_AddRelationCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = enum_('CharRelationType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_relations_RelatedCharacterDeletedNotify(self, o, b):
        o['charId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_relations_RelatedCharacterInfoChangedNotify(self, o, b):
        o['charId'] = b.readLong()
        o['info'] = self.read_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo({'_t': 'OnlineCharacterInfo'},b)
        return o

    def read_ru_bdirect_overkings_cmd_relations_RelatedCharacterWentOfflineNotify(self, o, b):
        o['charId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_relations_RemoveRelationCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = enum_('CharRelationType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_services_ClientTopNotify(self, o, b):
        o['type'] = enum_('ClientTopNotifyType', b.readInt())
        o['value'] = b.readDouble()
        return o

    def read_ru_bdirect_overkings_cmd_shop_AbstractBuyCommand(self, o, b):
        o['allowPlatinumPart'] = b.readByte() == 1
        o['bagId'] = b.readLong()
        if b.readByte() == 1:
            o['bagOrder'] = b.readInt()
        o['count'] = b.readInt()
        o['seqId'] = b.readInt()
        o['slotId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_BuyItemCommand(self, o, b):
        o['allowPlatinumPart'] = b.readByte() == 1
        o['bagId'] = b.readLong()
        if b.readByte() == 1:
            o['bagOrder'] = b.readInt()
        o['count'] = b.readInt()
        o['seqId'] = b.readInt()
        o['slotId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_BuyItemGlobalCommand(self, o, b):
        o['allowPlatinumPart'] = b.readByte() == 1
        o['bagId'] = b.readLong()
        if b.readByte() == 1:
            o['bagOrder'] = b.readInt()
        o['count'] = b.readInt()
        o['seqId'] = b.readInt()
        o['slotId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_BuybackItemCommand(self, o, b):
        o['bagId'] = b.readLong()
        if b.readByte() == 1:
            o['bagOrder'] = b.readInt()
        o['order'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_BuybackItemReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['buyback'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['buyback'][_loc4_] = self.read_ru_bdirect_overkings_dto_shop_BuyBackSlotDto({'_t': 'BuyBackSlotDto'},b)
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_GetRepairAllPriceCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_GetRepairPriceCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_GetRepairPriceReply(self, o, b):
        o['price'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_GetShopStateCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['suitableOnly'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_shop_GetShopStateGlobalCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['suitableOnly'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_shop_GetShopStateGlobalReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        _loc3_ = b.readInt()
        o['sets'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['sets'][_loc4_] = self.read_ru_bdirect_overkings_dto_shop_ShopSlotsSet({'_t': 'ShopSlotsSet'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_shop_GetShopStateReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['buyback'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['buyback'][_loc4_] = self.read_ru_bdirect_overkings_dto_shop_BuyBackSlotDto({'_t': 'BuyBackSlotDto'},b)
            _loc4_ += 1
        o['categoryFilter'] = b.readByte() == 1
        o['price'] = self.readMap(b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        _loc3_ = b.readInt()
        o['sets'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['sets'][_loc4_] = self.read_ru_bdirect_overkings_dto_shop_ShopSlotsSet({'_t': 'ShopSlotsSet'},b)
            _loc4_ += 1
        o['shopKind'] = enum_('ShopKind', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_shop_RepairAllCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_RepairCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_SellItemCommand(self, o, b):
        o['count'] = b.readInt()
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_shop_SellItemReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['buyback'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['buyback'][_loc4_] = self.read_ru_bdirect_overkings_dto_shop_BuyBackSlotDto({'_t': 'BuyBackSlotDto'},b)
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_social_AttachCharacterToSocialCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_social_DetachCharacterFromSocialCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_social_LinkAccountToSocialCommand(self, o, b):
        if b.readByte() == 1:
            o['birthday'] = b.readLong()
        if b.readByte() == 1:
            o['city'] = b.readString()
        if b.readByte() == 1:
            o['firstName'] = b.readString()
        if b.readByte() == 1:
            o['imageId'] = b.readString()
        o['seqId'] = b.readInt()
        o['sex'] = enum_('Sex', b.readInt())
        o['socialId'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_stats_AbstractStatsCommand(self, o, b):
        o['authKey'] = self.readByteArray(b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_stats_ConfirmStatsDownloadCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['authKey'] = self.readByteArray(b)
        _loc3_ = b.readInt()
        o['ids'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['ids'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        o['sequenceId'] = b.readInt()
        o['serverId'] = self.read_ru_bdirect_overkings_dto_b2b_ServerId({'_t': 'ServerId'},b)
        return o

    def read_ru_bdirect_overkings_cmd_stats_ConfirmStatsDownloadReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['sequenceId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_stats_GetStatsAuthTokenCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_stats_GetStatsAuthTokenReply(self, o, b):
        o['authToken'] = b.readString()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['timestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_stats_GetStatsEntriesCommand(self, o, b):
        o['authKey'] = self.readByteArray(b)
        o['countLimit'] = b.readInt()
        o['seqId'] = b.readInt()
        o['serverId'] = self.read_ru_bdirect_overkings_dto_b2b_ServerId({'_t': 'ServerId'},b)
        o['sizeLimit'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_stats_GetStatsEntriesReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['serializedEntries'] = self.readByteArray(b)
        return o

    def read_ru_bdirect_overkings_cmd_statusauction_GetStatusAuctionStateCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_statusauction_GetStatusAuctionStateReply(self, o, b):
        o['diamondBalance'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['state'] = self.read_ru_bdirect_overkings_dto_StatusAuctionState({'_t': 'StatusAuctionState'},b)
        return o

    def read_ru_bdirect_overkings_cmd_statusauction_StatusAuctionBidCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['value'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_statusauction_StatusAuctionStateChangedNotify(self, o, b):
        o['state'] = self.read_ru_bdirect_overkings_dto_StatusAuctionState({'_t': 'StatusAuctionState'},b)
        return o

    def read_ru_bdirect_overkings_cmd_system_AbstractSaveConfigCommand(self, o, b):
        o['data'] = self.readByteArray(b)
        o['seqId'] = b.readInt()
        o['typeId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_system_CaptchaCommand(self, o, b):
        o['captchaLevel'] = b.readInt()
        o['seqId'] = b.readInt()
        o['success'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_system_ClientExceptionCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['text'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_system_EnterServiceCommand(self, o, b):
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['serviceInstanceId'] = self.read_ru_bdirect_overkings_dto_services_InstanceId({'_t': 'InstanceId'},b)
        o['targetServiceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        return o

    def read_ru_bdirect_overkings_cmd_system_EnterServiceReply(self, o, b):
        if b.readByte() == 1:
            o['captchaLevel'] = b.readInt()
        if b.readByte() == 1:
            o['difficultyLevel'] = enum_('DifficultyLevel', b.readInt())
        o['replyOn'] = b.readInt()
        o['result'] = enum_('EnterServiceResult', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_system_JoinPvPCommand(self, o, b):
        o['mateId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_system_LeaveServiceCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['serviceInstanceId'] = self.read_ru_bdirect_overkings_dto_services_ServiceInstanceId({'_t': 'ServiceInstanceId'},b)
        return o

    def read_ru_bdirect_overkings_cmd_system_LoadConfigReply(self, o, b):
        o['data'] = self.readByteArray(b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_system_PingCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_system_SaveAccountConfigCommand(self, o, b):
        o['data'] = self.readByteArray(b)
        o['seqId'] = b.readInt()
        o['typeId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_system_SaveCharConfigCommand(self, o, b):
        o['data'] = self.readByteArray(b)
        o['seqId'] = b.readInt()
        o['typeId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_system_SaveConnectionInfoCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['speed'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_system_ServiceDisconnectNotify(self, o, b):
        return o

    def read_ru_bdirect_overkings_cmd_system_ShutdownNotify(self, o, b):
        if b.readByte() == 1:
            o['downtimeDuration'] = b.readString()
        o['millisLeft'] = b.readLong()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetOwnTournamentTeamCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentInfoCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentInfoReply(self, o, b):
        if b.readByte() == 1:
            o['info'] = AbstractTournamentInfo(self.read(b))
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentNameCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentNameReply(self, o, b):
        if b.readByte() == 1:
            o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['replyOn'] = b.readInt()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['result'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['result'][_loc4_] = self.read_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfo({'_t': 'TournamentRatingInfo'},b)
                _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingsCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['charIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['charIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingsReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['replyOn'] = b.readInt()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['result'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['result'][_loc4_] = self.read_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfos({'_t': 'TournamentRatingInfos'},b)
                _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentRemindersCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentRemindersReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['tournaments'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['tournaments'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_TournamentReminder({'_t': 'TournamentReminder'},b)
                _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentRoundCommand(self, o, b):
        o['roundId'] = b.readInt()
        o['seqId'] = b.readInt()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentRoundReply(self, o, b):
        o['replyOn'] = b.readInt()
        if b.readByte() == 1:
            o['round'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentRound({'_t': 'TournamentRound'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['teamId'] = b.readLong()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamsCommand(self, o, b):
        o['pageId'] = b.readInt()
        o['seqId'] = b.readInt()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamsReply(self, o, b):
        if b.readByte() == 1:
            o['page'] = self.read_ru_bdirect_overkings_dto_tournament_team_TeamsPage({'_t': 'TeamsPage'},b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentsListCommand(self, o, b):
        o['includeFinished'] = b.readByte() == 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_GetTournamentsListReply(self, o, b):
        if b.readByte() == 1:
            o['list'] = self.readList(b)
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_LeaveTournamentCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_tournament_TournamentTeamReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['team'] = self.read_ru_bdirect_overkings_dto_tournament_team_TeamDto({'_t': 'TeamDto'},b)
        return o

    def read_ru_bdirect_overkings_cmd_trade_CancelTradeCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_trade_CancelTradeNotify(self, o, b):
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['type'] = enum_('TradeCancelType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_trade_CommitTradeOfferCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['version'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_trade_CommitTradeOfferNotify(self, o, b):
        o['result'] = enum_('TradeCommitResult', b.readInt())
        o['version'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_trade_CommitTradeOfferReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['result'] = enum_('TradeCommitResult', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferCommand(self, o, b):
        o['seqId'] = b.readInt()
        o['version'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferNotify(self, o, b):
        o['result'] = enum_('TradePrepareResult', b.readInt())
        o['version'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferReply(self, o, b):
        o['replyOn'] = b.readInt()
        o['result'] = enum_('TradePrepareResult', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_trade_TradeInviteCommand(self, o, b):
        o['charId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_trade_TradeInviteNotify(self, o, b):
        o['initiatorName'] = b.readString()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['proposalId'] = b.readLong()
        o['proposerId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_trade_TradeInviteResponseCommand(self, o, b):
        o['proposalId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['type'] = enum_('ProposalResponseType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_trade_TradeInviteResponseNotify(self, o, b):
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['partnerId'] = b.readLong()
        o['partnerName'] = b.readString()
        o['respondedProposalId'] = b.readLong()
        o['type'] = enum_('ProposalResponseType', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_trade_TradePropositionsUpdatedNotify(self, o, b):
        o['offer'] = self.read_ru_bdirect_overkings_dto_trade_TradeProposition({'_t': 'TradeProposition'},b)
        o['partnerUpdate'] = b.readByte() == 1
        o['request'] = self.read_ru_bdirect_overkings_dto_trade_TradeProposition({'_t': 'TradeProposition'},b)
        o['version'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_trade_UpdateTradeOfferCommand(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['itemIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['itemIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['money'] = b.readLong()
        _loc3_ = b.readInt()
        o['positions'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['positions'][_loc4_] = b.readInt()
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_ActivateDifficultyLevelCommand(self, o, b):
        o['difficultyLevel'] = enum_('DifficultyLevel', b.readInt())
        o['seqId'] = b.readInt()
        o['targetServiceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        o['useBonus'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_useitem_ActivatePremiumAccountCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_AddBonusCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_AddBonusCommandSuccessReply(self, o, b):
        o['maxBonusCountLimit'] = b.readByte() == 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['success'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_useitem_AddToItemSetCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_ApplyClanEmblemCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_AvoidPvPQuotaCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_CancelDeleteCharacterCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_CharmItemCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_ClanCreationCheckCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_ClanCreationCommand(self, o, b):
        o['clanName'] = b.readString()
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_DefendLevelNullifyCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_DeleteCharacterCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_DeleteCharacterReply(self, o, b):
        o['millisTillDelete'] = b.readLong()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_DowngradeItemSetCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_DrinkPotionByPrototypeCommand(self, o, b):
        o['count'] = b.readInt()
        o['prototypeId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_DrinkPotionCommand(self, o, b):
        o['count'] = b.readInt()
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_GetRepairByKitPriceCommand(self, o, b):
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_GetRepairByKitPriceReply(self, o, b):
        o['count'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_GetValidSetItemsCommand(self, o, b):
        o['itemPrototypeId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_GetValidSetItemsReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['itemIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['itemIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        o['setName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_LearnRecipeCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_MutateSpectralItemCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_MutateToItemCommand(self, o, b):
        o['itemId'] = b.readLong()
        if b.readByte() == 1:
            o['preferredContainerId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_RemoveFromItemSetCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_RemoveNegativeBonusesCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_RenameCharacterCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['name'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_RenameCharacterReply(self, o, b):
        o['name'] = b.readString()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_RenameClanCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['name'] = b.readString()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_RenameClanReply(self, o, b):
        o['name'] = b.readString()
        o['replyOn'] = b.readInt()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_RepairByKitCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_ReplenishCraftPointsCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_ReplenishCraftPointsReply(self, o, b):
        o['delta'] = b.readInt()
        o['replyOn'] = b.readInt()
        o['replyTimestamp'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_SendProfileGiftCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['message'] = b.readString()
        o['seqId'] = b.readInt()
        o['targetCharName'] = b.readString()
        o['visibility'] = enum_('ProfileGiftSenderVisibility', b.readInt())
        return o

    def read_ru_bdirect_overkings_cmd_useitem_ShuffleBonusesCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_TeleportCharacterCommand(self, o, b):
        o['itemId'] = b.readLong()
        if b.readByte() == 1:
            o['locationId'] = b.readInt()
        o['seqId'] = b.readInt()
        if b.readByte() == 1:
            o['serviceId'] = b.readString()
        o['useRunicStone'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusCatalystCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusExtractorCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        o['targetItemId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseDampCleanerCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseExperienceGrowthEnablerCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseExperienceNullifierCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseForStatusPointsCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseItemCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseLotteryTicketCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UseLotteryTicketReply(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['replyOn'] = b.readInt()
        _loc3_ = b.readInt()
        o['result'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['result'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
            _loc4_ += 1
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_useitem_UsePvpStaticticsNullifierCommand(self, o, b):
        o['itemId'] = b.readLong()
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_vkvotes_BuyPremiumAccountVkCommand(self, o, b):
        o['duration'] = enum_('PremiumAccountDuration', b.readInt())
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_cmd_vkvotes_ConvertVkontakteVotesCommand(self, o, b):
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_AbstractPage(self, o, b):
        o['pageSize'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_ClientGameConstants(self, o, b):
        return o

    def read_ru_bdirect_overkings_dto_GlobalCharIdDto(self, o, b):
        o['charId'] = b.readLong()
        o['clusterId'] = enum_('ClusterId', b.readByte())
        return o

    def read_ru_bdirect_overkings_dto_SerialEdge(self, o, b):
        o['p1'] = self.read_ru_bdirect_overkings_dto_SerialPoint({'_t': 'SerialPoint'},b)
        o['p2'] = self.read_ru_bdirect_overkings_dto_SerialPoint({'_t': 'SerialPoint'},b)
        return o

    def read_ru_bdirect_overkings_dto_SerialPathNode(self, o, b):
        o['t'] = b.readLong()
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_SerialPoint(self, o, b):
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_ServiceBanner(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['activatedAccessible'] = b.readByte() == 1
        if b.readByte() == 1:
            o['activatedLevel'] = enum_('DifficultyLevel', b.readInt())
        o['castleBfUnlockTime'] = b.readLong()
        if b.readByte() == 1:
            o['description'] = b.readString()
        o['isCastleBattlefield'] = b.readByte() == 1
        o['isLockedToSomeCastle'] = b.readByte() == 1
        o['name'] = b.readString()
        if b.readByte() == 1:
            o['npcStatus'] = enum_('NPCStatus', b.readInt())
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['questIds'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['questIds'][_loc4_] = b.readLong()
                _loc4_ += 1
        if b.readByte() == 1:
            o['requiredQuestPrototypeId'] = b.readLong()
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['serviceKeys'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['serviceKeys'][_loc4_] = self.read_ru_bdirect_overkings_dto_advmap_ServiceKey({'_t': 'ServiceKey'},b)
                _loc4_ += 1
        o['serviceType'] = enum_('ServiceType', b.readInt())
        if b.readByte() == 1:
            o['specificDescription'] = (self.read(b))
        o['turnPoints'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_ServiceBattlefieldBanner(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['allowsChangeDifficultyLevel'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['bosses'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['bosses'][_loc4_] = b.readString()
            _loc4_ += 1
        o['difficultyLevel'] = enum_('DifficultyLevel', b.readInt())
        if b.readByte() == 1:
            o['exhaustion'] = enum_('ServiceExhaustion', b.readInt())
        o['fabledUnlocks'] = b.readInt()
        o['godlikeUnlocks'] = b.readInt()
        o['groupBattlefield'] = b.readByte() == 1
        o['legendaryUnlocks'] = b.readInt()
        _loc3_ = b.readInt()
        o['locks'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locks'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceLock({'_t': 'ServiceLock'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['megabosses'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['megabosses'][_loc4_] = b.readString()
            _loc4_ += 1
        if b.readByte() == 1:
            o['minimalMonsterLevel'] = b.readInt()
        o['monsterPower'] = b.readDouble()
        _loc3_ = b.readInt()
        o['monsters'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['monsters'][_loc4_] = b.readString()
            _loc4_ += 1
        o['multiStage'] = b.readByte() == 1
        if b.readByte() == 1:
            o['passedDifficulty'] = enum_('DifficultyLevel', b.readInt())
        o['strictlySingle'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_StatusAuctionState(self, o, b):
        o['currency'] = enum_('ShopCurrency', b.readInt())
        if b.readByte() == 1:
            o['currentBid'] = b.readLong()
        o['isHighestBidder'] = b.readByte() == 1
        o['isHighestBidderInClan'] = b.readByte() == 1
        o['millisLeft'] = b.readLong()
        o['minimalBid'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_account_AuthSessionResult(self, o, b):
        if b.readByte() == 1:
            o['battlefieldContentInfo'] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldContentInfo({'_t': 'BattlefieldContentInfo'},b)
        o['success'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_account_AuthTrialSessionResult(self, o, b):
        o['battlefieldContentInfo'] = self.read_ru_bdirect_overkings_dto_battlefield_BattlefieldContentInfo({'_t': 'BattlefieldContentInfo'},b)
        o['quickPanelConfig'] = self.read_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig({'_t': 'QuickPanelConfig'},b)
        return o

    def read_ru_bdirect_overkings_dto_admin_DampAction(self, o, b):
        o['channelType'] = enum_('ChannelType2', b.readInt())
        if b.readByte() == 1:
            o['customLevel'] = enum_('DampLevel', b.readInt())
        o['deleteMessages'] = b.readByte() == 1
        o['reason'] = enum_('DampReason', b.readInt())
        o['recommendBan'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_advmap_AdvMap(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['description'] = b.readString()
        o['mapId'] = b.readInt()
        o['maxLevel'] = b.readInt()
        o['minLevel'] = b.readInt()
        o['name'] = b.readString()
        _loc3_ = b.readInt()
        o['servicePoints'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePoints'][_loc4_] = self.read_ru_bdirect_overkings_dto_advmap_ServicePointRef({'_t': 'ServicePointRef'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_advmap_AdvMapEdge(self, o, b):
        o['destId'] = b.readInt()
        o['id'] = b.readInt()
        o['srcId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_advmap_AdvMapNode(self, o, b):
        o['id'] = b.readInt()
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_advmap_AdvMapPortalInfo(self, o, b):
        if b.readByte() == 1:
            o['destinationMapId'] = b.readInt()
        o['portalType'] = enum_('PortalType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_advmap_AdvMapServicePoint(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['id'] = b.readString()
        _loc3_ = b.readInt()
        o['nodes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['nodes'][_loc4_] = b.readInt()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_advmap_AdvMapServicePointInfo(self, o, b):
        o['locationId'] = b.readInt()
        o['name'] = b.readString()
        o['serviceId'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_advmap_CastleStateDto(self, o, b):
        if b.readByte() == 1:
            o['besiegingClanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['isHighestBidder'] = b.readByte() == 1
        o['millisTillStatusChange'] = b.readLong()
        o['name'] = b.readString()
        if b.readByte() == 1:
            o['ownerClanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        if b.readByte() == 1:
            o['resourcePoint'] = self.read_ru_bdirect_overkings_dto_advmap_ResourcePointStateDto({'_t': 'ResourcePointStateDto'},b)
        o['status'] = enum_('CastleStatus', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_advmap_LocationInfo(self, o, b):
        o['mapId'] = b.readInt()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_advmap_PathEdgeRef(self, o, b):
        o['id'] = b.readInt()
        o['nodeDestRef'] = b.readInt()
        o['nodeSrcRef'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_advmap_ResourcePointStateDto(self, o, b):
        o['captured'] = b.readByte() == 1
        o['kind'] = enum_('ResourcePointKind', b.readInt())
        if b.readByte() == 1:
            o['millisTillStatusChange'] = b.readLong()
        if b.readByte() == 1:
            o['pillagerCharId'] = b.readLong()
        if b.readByte() == 1:
            o['pillagerCharName'] = b.readString()
        o['status'] = enum_('ResourcePointStatus', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_advmap_ServiceKey(self, o, b):
        o['itemPrototypeId'] = b.readLong()
        o['quantity'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_advmap_ServicePointRef(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['enabled'] = b.readByte() == 1
        o['enterNode'] = b.readInt()
        o['id'] = b.readString()
        _loc3_ = b.readInt()
        o['nodes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['nodes'][_loc4_] = b.readInt()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['serviceTypes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['serviceTypes'][_loc4_] = enum_('ServiceType', b.readInt())
            _loc4_ += 1
        o['teleportable'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_arena_JoinSkirmishResult(self, o, b):
        if b.readByte() == 1:
            o['error'] = enum_('CommandError', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_arena_SkirmishAchieveDto(self, o, b):
        o['name'] = enum_('SkirmishAchieveName', b.readInt())
        o['value'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_arena_SkirmishInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['id'] = self.read_ru_bdirect_overkings_dto_services_InstanceId({'_t': 'InstanceId'},b)
        _loc3_ = b.readInt()
        o['participants'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['participants'][_loc4_] = self.read_ru_bdirect_overkings_dto_arena_SkirmishParticipantDto({'_t': 'SkirmishParticipantDto'},b)
            _loc4_ += 1
        o['state'] = self.read_ru_bdirect_overkings_dto_arena_SkirmishStateDto({'_t': 'SkirmishStateDto'},b)
        return o

    def read_ru_bdirect_overkings_dto_arena_SkirmishParticipantDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['charClass'] = enum_('CharClass', b.readInt())
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['clanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['deathCount'] = b.readInt()
        o['initialRating'] = self.read_ru_bdirect_overkings_dto_chars_PvPRating({'_t': 'PvPRating'},b)
        o['killCount'] = b.readInt()
        o['level'] = b.readInt()
        o['looseCount'] = b.readInt()
        _loc3_ = b.readInt()
        o['mateIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['mateIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['name'] = b.readString()
        o['rating'] = self.read_ru_bdirect_overkings_dto_chars_PvPRating({'_t': 'PvPRating'},b)
        o['winChanged'] = b.readLong()
        o['winCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_arena_SkirmishRewardDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['achieves'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['achieves'][_loc4_] = self.read_ru_bdirect_overkings_dto_arena_SkirmishAchieveDto({'_t': 'SkirmishAchieveDto'},b)
            _loc4_ += 1
        o['diamondPartReward'] = b.readInt()
        o['winPoints'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_arena_SkirmishStateDto(self, o, b):
        o['currentPlayers'] = b.readInt()
        o['finishTime'] = b.readLong()
        o['requiredPlayers'] = b.readInt()
        o['status'] = enum_('SkirmishStatus', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_arena_SkirmishesStateDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['active'] = b.readByte() == 1
        if b.readByte() == 1:
            o['activeSkirmishId'] = self.read_ru_bdirect_overkings_dto_services_InstanceId({'_t': 'InstanceId'},b)
        if b.readByte() == 1:
            o['ambushCharId'] = b.readLong()
        o['arenaState'] = enum_('ArenaState', b.readInt())
        if b.readByte() == 1:
            o['pausedUntil'] = b.readLong()
        if b.readByte() == 1:
            o['reward'] = self.read_ru_bdirect_overkings_dto_arena_SkirmishRewardDto({'_t': 'SkirmishRewardDto'},b)
        _loc3_ = b.readInt()
        o['skirmishes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['skirmishes'][_loc4_] = self.read_ru_bdirect_overkings_dto_arena_SkirmishInfo({'_t': 'SkirmishInfo'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_auction_AuctionLot(self, o, b):
        if b.readByte() == 1:
            o['buyOutPrice'] = b.readLong()
        o['creator'] = b.readString()
        o['currentPrice'] = b.readLong()
        o['expirationTime'] = b.readLong()
        o['item'] = self.read_ru_bdirect_overkings_dto_items_ItemInstance({'_t': 'ItemInstance'},b)
        o['minNextBid'] = b.readLong()
        o['status'] = enum_('AuctionLotBidStatus', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_auction_AuctionQuery(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['fromLevel'] = b.readInt()
        o['namePart'] = b.readString()
        if b.readByte() == 1:
            o['rarity'] = enum_('ItemRarity', b.readInt())
        if b.readByte() == 1:
            o['reqCharClass'] = enum_('CharClass', b.readInt())
        o['scope'] = enum_('AuctionSearchScope', b.readInt())
        _loc3_ = b.readInt()
        o['sortFields'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['sortFields'][_loc4_] = enum_('AuctionSortField', b.readInt())
            _loc4_ += 1
        o['sortOrder'] = b.readByte() == 1
        o['toLevel'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_b2b_HostInfo(self, o, b):
        o['publicHostName'] = b.readString()
        o['publicPort'] = b.readInt()
        o['serverId'] = self.read_ru_bdirect_overkings_dto_b2b_ServerId({'_t': 'ServerId'},b)
        return o

    def read_ru_bdirect_overkings_dto_b2b_ServerId(self, o, b):
        o['id'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_bank_BankContainersDiff(self, o, b):
        o['containersDiff'] = self.read_ru_bdirect_overkings_dto_items_ContainersDiff({'_t': 'ContainersDiff'},b)
        if b.readByte() == 1:
            o['nextSlotPrice'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_bank_BankState(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['balance'] = b.readLong()
        o['chestsContainerId'] = b.readLong()
        _loc3_ = b.readInt()
        o['containers'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['containers'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ContainerDiff({'_t': 'ContainerDiff'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['nextSlotPrice'] = b.readLong()
        o['version'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_bank_SharedBankDiff(self, o, b):
        o['balance'] = b.readLong()
        if b.readByte() == 1:
            o['containersDiff'] = self.read_ru_bdirect_overkings_dto_bank_BankContainersDiff({'_t': 'BankContainersDiff'},b)
        o['version'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_BFUnit(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['abilities'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['abilities'][_loc4_] = enum_('StatFirstName', b.readInt())
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['buffEffects'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['buffEffects'][_loc4_] = self.read_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo({'_t': 'BuffInfo'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['character'] = self.read_ru_bdirect_overkings_dto_chars_CharacterLiteDto({'_t': 'CharacterLiteDto'},b)
        o['currentHitPoints'] = b.readInt()
        o['directionX'] = b.readInt()
        o['directionY'] = b.readInt()
        _loc3_ = b.readInt()
        o['dotEffects'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['dotEffects'][_loc4_] = self.read_ru_bdirect_overkings_cmd_battlefield_ability_DotInfo({'_t': 'DotInfo'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemPrototypeIds'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemPrototypeIds'][_loc4_] = b.readLong()
                _loc4_ += 1
        o['level'] = b.readInt()
        o['maxHitPoints'] = b.readInt()
        if b.readByte() == 1:
            o['monster'] = self.read_ru_bdirect_overkings_dto_battlefield_MonsterLite({'_t': 'MonsterLite'},b)
        o['relation'] = enum_('UnitRelation', b.readInt())
        _loc3_ = b.readInt()
        o['stateEffects'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['stateEffects'][_loc4_] = self.read_ru_bdirect_overkings_dto_battlefield_UnitState({'_t': 'UnitState'},b)
            _loc4_ += 1
        o['unitId'] = b.readLong()
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_BattlefieldAbilityInfo(self, o, b):
        o['abilityFor'] = b.readInt()
        o['abilityStatName'] = enum_('StatFirstName', b.readInt())
        o['cooldown'] = b.readInt()
        o['enabled'] = b.readByte() == 1
        o['level'] = b.readInt()
        o['remainingCooldown'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_BattlefieldAirObject(self, o, b):
        o['directionX'] = b.readInt()
        o['directionY'] = b.readInt()
        o['id'] = b.readInt()
        o['originX'] = b.readInt()
        o['originY'] = b.readInt()
        o['sourceId'] = b.readLong()
        o['speed'] = b.readInt()
        if b.readByte() == 1:
            o['targetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_BattlefieldBag(self, o, b):
        o['id'] = b.readLong()
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_BattlefieldContentInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['backgroundImageId'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['backgroundImageId'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['forceSilentMessages'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['imageResources'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['imageResources'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['monsterVisualTypeAbilities'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['monsterVisualTypeAbilities'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_VisualTypeWithAbilities({'_t': 'VisualTypeWithAbilities'},b)
            _loc4_ += 1
        o['sectorDelta'] = b.readInt()
        _loc3_ = b.readInt()
        o['sectorWidth'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['sectorWidth'][_loc4_] = b.readInt()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['topHeight'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['topHeight'][_loc4_] = b.readInt()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['corpseCondition'] = b.readInt()
        o['corpseId'] = b.readLong()
        o['directionX'] = b.readInt()
        o['directionY'] = b.readInt()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['filter'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['filter'][_loc4_] = b.readFloat()
                _loc4_ += 1
        if b.readByte() == 1:
            o['linkedObstacleId'] = b.readLong()
        o['name'] = b.readString()
        if b.readByte() == 1:
            o['unitId'] = b.readLong()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['visiblePrototypeIds'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['visiblePrototypeIds'][_loc4_] = b.readLong()
                _loc4_ += 1
        o['visualType'] = enum_('VisualType', b.readInt())
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObject(self, o, b):
        o['id'] = b.readLong()
        o['radius'] = b.readInt()
        o['type'] = enum_('BattlefieldGroundObjectType', b.readInt())
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_BriefPlayerInfo(self, o, b):
        o['charChass'] = enum_('CharClass', b.readInt())
        o['charId'] = b.readLong()
        o['enemy'] = b.readByte() == 1
        o['killed'] = b.readByte() == 1
        o['level'] = b.readInt()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_CharacterWithAbilities(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['abilities'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['abilities'][_loc4_] = enum_('StatFirstName', b.readInt())
            _loc4_ += 1
        if b.readByte() == 1:
            o['costumePrototypeId'] = b.readLong()
        _loc3_ = b.readInt()
        o['visiblePrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['visiblePrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['visualType'] = enum_('VisualType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_battlefield_FlashLine(self, o, b):
        o['color'] = b.readInt()
        o['x1'] = b.readInt()
        o['x2'] = b.readInt()
        o['y1'] = b.readInt()
        o['y2'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_FocusState(self, o, b):
        o['allyFocusLocked'] = b.readByte() == 1
        if b.readByte() == 1:
            o['allyTargetId'] = b.readLong()
        o['enemyFocusLocked'] = b.readByte() == 1
        if b.readByte() == 1:
            o['enemyTargetId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_LootingItemChange(self, o, b):
        o['bet'] = enum_('LootingBet', b.readInt())
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['itemEssential'] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
        return o

    def read_ru_bdirect_overkings_dto_battlefield_LootingItemState(self, o, b):
        o['acceptRequestCount'] = b.readInt()
        o['item'] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
        o['needRequestCount'] = b.readInt()
        o['possibleBets'] = b.readInt()
        o['visibleBets'] = b.readInt()
        o['yourBet'] = enum_('LootingBet', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_battlefield_MonsterLite(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['bossHitbar'] = b.readByte() == 1
        o['dynamicLevel'] = b.readByte() == 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['filter'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['filter'][_loc4_] = b.readFloat()
                _loc4_ += 1
        o['forceHideHitbar'] = b.readByte() == 1
        o['level'] = b.readInt()
        if b.readByte() == 1:
            o['linkedObstacleId'] = b.readLong()
        _loc3_ = b.readInt()
        o['monsterKinds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['monsterKinds'][_loc4_] = enum_('MonsterKind', b.readInt())
            _loc4_ += 1
        if b.readByte() == 1:
            o['parentId'] = b.readLong()
        if b.readByte() == 1:
            o['parentName'] = b.readString()
        o['parentPlayer'] = b.readByte() == 1
        o['prototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['summonAbilityIconName'] = enum_('StatFirstName', b.readInt())
        if b.readByte() == 1:
            o['summonItemPrototypeId'] = b.readLong()
        o['textresourceId'] = b.readString()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['visiblePrototypeIds'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['visiblePrototypeIds'][_loc4_] = b.readLong()
                _loc4_ += 1
        o['visualClass'] = enum_('VisualType', b.readInt())
        if b.readByte() == 1:
            o['visualTypeEffect'] = enum_('VisualTypeEffect', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_battlefield_Obstacle(self, o, b):
        o['clickable'] = b.readByte() == 1
        o['id'] = b.readLong()
        o['isBackgroundObject'] = b.readByte() == 1
        o['resourceId'] = b.readLong()
        if b.readByte() == 1:
            o['role'] = enum_('FixedGeoObjectRole', b.readInt())
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_battlefield_ProcAbilityInfo(self, o, b):
        if b.readByte() == 1:
            o['activationCause'] = enum_('ProcActivationCause', b.readInt())
        if b.readByte() == 1:
            o['executionType'] = enum_('ProcExecutionType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_battlefield_UnitState(self, o, b):
        o['statFirstName'] = enum_('StatFirstName', b.readInt())
        o['value'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_castles_CastleImmutableDto(self, o, b):
        o['castleId'] = b.readLong()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_castles_CastleLiteDto(self, o, b):
        o['castleId'] = b.readLong()
        o['level'] = b.readInt()
        o['locationId'] = b.readInt()
        o['maxLevel'] = b.readInt()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chars_BackgroundProfileGiftDto(self, o, b):
        o['millisSinceCreation'] = b.readLong()
        o['prototypeId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chars_CharIdWithClass(self, o, b):
        o['charClass'] = enum_('CharClass', b.readInt())
        o['charId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chars_CharacterAwaitingDeletion(self, o, b):
        o['id'] = b.readLong()
        o['millisTillDelete'] = b.readLong()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chars_CharacterBalance(self, o, b):
        o['money'] = b.readLong()
        o['platinum'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chars_CharacterInfo(self, o, b):
        o['character'] = self.read_ru_bdirect_overkings_dto_chars_CharacterLiteDto({'_t': 'CharacterLiteDto'},b)
        if b.readByte() == 1:
            o['clanName'] = b.readString()
        o['enabled'] = b.readByte() == 1
        o['lastLogin'] = b.readLong()
        if b.readByte() == 1:
            o['regionId'] = b.readLong()
        o['stats'] = self.read_ru_bdirect_overkings_dto_chars_CharacterStatsDto({'_t': 'CharacterStatsDto'},b)
        return o

    def read_ru_bdirect_overkings_dto_chars_CharacterLiteDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['accountId'] = b.readLong()
        if b.readByte() == 1:
            o['badgeId'] = b.readLong()
        o['clazz'] = enum_('CharClass', b.readInt())
        if b.readByte() == 1:
            o['costumePrototypeId'] = b.readLong()
        o['dealerRank'] = b.readInt()
        o['defendLevel'] = b.readInt()
        o['enabled'] = b.readByte() == 1
        o['equipmentBagId'] = b.readLong()
        o['expirience'] = b.readLong()
        o['id'] = b.readLong()
        o['level'] = b.readInt()
        o['locationId'] = b.readInt()
        o['mapNodeId'] = b.readInt()
        o['name'] = b.readString()
        o['nextLevelExpirience'] = b.readLong()
        o['nextPvpLevelPoints'] = b.readLong()
        o['prevLevelExpirience'] = b.readLong()
        o['pvpLevel'] = b.readInt()
        o['rankForItems'] = b.readInt()
        o['rankForItemsUntil'] = b.readLong()
        o['ratingPoints'] = b.readDouble()
        o['statusPoints'] = b.readLong()
        _loc3_ = b.readInt()
        o['visiblePrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['visiblePrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['visualType'] = enum_('VisualType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_chars_CharacterProgressInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['castleBuffs'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['castleBuffs'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['ownedCastleNames'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['ownedCastleNames'][_loc4_] = b.readString()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['uniqueEvents'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['uniqueEvents'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_UniqueEvent({'_t': 'UniqueEvent'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_chars_CharacterPublic(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['badgeId'] = b.readLong()
        o['clazz'] = enum_('CharClass', b.readInt())
        if b.readByte() == 1:
            o['costumePrototypeId'] = b.readLong()
        o['dealerRank'] = b.readInt()
        o['enabled'] = b.readByte() == 1
        o['equipmentBagId'] = b.readLong()
        o['id'] = b.readLong()
        o['level'] = b.readInt()
        o['name'] = b.readString()
        o['nextPvpLevelPoints'] = b.readLong()
        o['pvpLevel'] = b.readInt()
        o['rankForItems'] = b.readInt()
        o['rankForItemsUntil'] = b.readLong()
        o['ratingPoints'] = b.readDouble()
        o['statusPoints'] = b.readLong()
        _loc3_ = b.readInt()
        o['visiblePrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['visiblePrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['visualType'] = enum_('VisualType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_chars_CharacterStatMultiplier(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['charClass'] = enum_('CharClass', b.readInt())
        _loc3_ = b.readInt()
        o['multipliers'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['multipliers'][_loc4_] = b.readDouble()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_chars_CharacterStatsDto(self, o, b):
        o['baseStats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        o['stats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        return o

    def read_ru_bdirect_overkings_dto_chars_DropRestrictions(self, o, b):
        o['bossDropLocked'] = b.readByte() == 1
        if b.readByte() == 1:
            o['exhaustion'] = enum_('ServiceExhaustion', b.readInt())
        o['experienceGrowthDisabled'] = b.readByte() == 1
        o['maxDropPenaltyK'] = b.readDouble()
        o['minDropPenaltyK'] = b.readDouble()
        o['premiumUntil'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chars_GroupInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['members'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['members'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_GroupMember({'_t': 'GroupMember'},b)
            _loc4_ += 1
        o['owner'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chars_GroupMember(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['costumePrototypeId'] = b.readLong()
        o['locationId'] = b.readInt()
        o['name'] = b.readString()
        o['nodeId'] = b.readInt()
        if b.readByte() == 1:
            o['servicePoint'] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
        _loc3_ = b.readInt()
        o['visiblePrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['visiblePrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['visualType'] = enum_('VisualType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_chars_ProfileGiftDto(self, o, b):
        o['id'] = b.readLong()
        if b.readByte() == 1:
            o['message'] = b.readString()
        o['millisSinceCreation'] = b.readLong()
        o['prototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['senderCharName'] = b.readString()
        o['visibility'] = enum_('ProfileGiftSenderVisibility', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_chars_PvPQuota(self, o, b):
        o['currentKills'] = b.readInt()
        o['currentPenalty'] = b.readInt()
        o['currentUniqueKills'] = b.readInt()
        o['maxKills'] = b.readInt()
        o['maxPenalty'] = b.readInt()
        o['maxUniqueKills'] = b.readInt()
        o['seasonsAvoided'] = b.readInt()
        o['timeLeft'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chars_PvPRating(self, o, b):
        o['absolutePoints'] = b.readDouble()
        o['rank'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_chars_PvPStats(self, o, b):
        o['ambushAttacksLost'] = b.readInt()
        o['ambushAttacksWon'] = b.readInt()
        o['ambushDefendsLost'] = b.readInt()
        o['ambushDefendsWon'] = b.readInt()
        o['attacksLost'] = b.readInt()
        o['attacksWon'] = b.readInt()
        o['canAttackMaxLevel'] = b.readInt()
        o['canAttackMaxRecommendedLevel'] = b.readInt()
        o['canAttackMinLevel'] = b.readInt()
        o['canBeAttackedMaxDefaultLevel'] = b.readInt()
        o['canBeAttackedMaxLevel'] = b.readInt()
        o['canBeAttackedMinLevel'] = b.readInt()
        o['defendsLost'] = b.readInt()
        o['defendsWon'] = b.readInt()
        o['duelsLost'] = b.readInt()
        o['duelsWon'] = b.readInt()
        o['groupDuelsLost'] = b.readInt()
        o['groupDuelsWon'] = b.readInt()
        o['quota'] = self.read_ru_bdirect_overkings_dto_chars_PvPQuota({'_t': 'PvPQuota'},b)
        return o

    def read_ru_bdirect_overkings_dto_chars_TooltipCharacterInfo(self, o, b):
        o['charClass'] = enum_('CharClass', b.readInt())
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        if b.readByte() == 1:
            o['clanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['dealer'] = b.readByte() == 1
        o['isCustodian'] = b.readByte() == 1
        o['isUnderscored'] = b.readByte() == 1
        o['level'] = b.readInt()
        o['name'] = b.readString()
        o['pvpLevel'] = b.readInt()
        o['socialLink'] = self.read_ru_bdirect_overkings_dto_social_ServerSocialLink({'_t': 'ServerSocialLink'},b)
        return o

    def read_ru_bdirect_overkings_dto_chars_UniqueEvent(self, o, b):
        o['difficultyLevel'] = enum_('DifficultyLevel', b.readInt())
        o['duration'] = b.readLong()
        o['id'] = b.readLong()
        o['type'] = enum_('UniqueEventType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_chars_VisualTypeWithAbilities(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['abilities'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['abilities'][_loc4_] = enum_('StatFirstName', b.readInt())
            _loc4_ += 1
        o['visualType'] = enum_('VisualType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_chars_achieve_AbstractAchieveDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['description'] = b.readString()
        o['gainTime'] = b.readLong()
        o['imageId'] = b.readLong()
        o['level'] = b.readInt()
        _loc3_ = b.readInt()
        o['provideAchievePoints'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['provideAchievePoints'][_loc4_] = b.readInt()
            _loc4_ += 1
        o['rarity'] = enum_('ItemRarity', b.readInt())
        o['text'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chars_achieve_AbstractAchieveGroupDto(self, o, b):
        o['currentAchievePoints'] = b.readInt()
        o['imageId'] = b.readLong()
        o['maxAchievePoints'] = b.readInt()
        o['name'] = enum_('AchieveGroupName', b.readInt())
        o['text'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chars_achieve_CharacterAchievesDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['concurrentGroups'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['concurrentGroups'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveGroupDto({'_t': 'ConcurrentAchieveGroupDto'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['progressGroups'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['progressGroups'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveGroupDto({'_t': 'ProgressAchieveGroupDto'},b)
            _loc4_ += 1
        o['totalPoints'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['bonusItems'] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
        if b.readByte() == 1:
            o['bonusStat'] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
        o['description'] = b.readString()
        o['gainTime'] = b.readLong()
        o['imageId'] = b.readLong()
        if b.readByte() == 1:
            o['leaderName'] = b.readString()
        if b.readByte() == 1:
            o['leaderPoints'] = b.readInt()
        o['level'] = b.readInt()
        o['name'] = enum_('ConcurrentAchieveName', b.readInt())
        if b.readByte() == 1:
            o['ownerName'] = b.readString()
        if b.readByte() == 1:
            o['points'] = b.readInt()
        _loc3_ = b.readInt()
        o['provideAchievePoints'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['provideAchievePoints'][_loc4_] = b.readInt()
            _loc4_ += 1
        o['provideStatusPoints'] = b.readInt()
        o['rarity'] = enum_('ItemRarity', b.readInt())
        o['text'] = b.readString()
        o['timeLeft'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveGroupDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['achieves'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['achieves'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveDto({'_t': 'ConcurrentAchieveDto'},b)
            _loc4_ += 1
        o['currentAchievePoints'] = b.readInt()
        o['imageId'] = b.readLong()
        o['maxAchievePoints'] = b.readInt()
        o['name'] = enum_('AchieveGroupName', b.readInt())
        o['rewardStatusPoints'] = b.readInt()
        o['text'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chars_achieve_DampCharacterResult(self, o, b):
        o['dampsRemained'] = b.readInt()
        o['duration'] = b.readLong()
        if b.readByte() == 1:
            o['error'] = enum_('CommandError', b.readInt())
        o['timeStamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['description'] = b.readString()
        o['gainTime'] = b.readLong()
        o['imageId'] = b.readLong()
        o['level'] = b.readInt()
        o['maxProgress'] = b.readInt()
        o['name'] = enum_('ProgressAchieveName', b.readInt())
        o['progress'] = b.readInt()
        _loc3_ = b.readInt()
        o['provideAchievePoints'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['provideAchievePoints'][_loc4_] = b.readInt()
            _loc4_ += 1
        o['rarity'] = enum_('ItemRarity', b.readInt())
        o['text'] = b.readString()
        o['x'] = b.readInt()
        o['y'] = b.readInt()
        o['z'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveGroupDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['achieves'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['achieves'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveDto({'_t': 'ProgressAchieveDto'},b)
            _loc4_ += 1
        o['currentAchievePoints'] = b.readInt()
        o['imageId'] = b.readLong()
        o['maxAchievePoints'] = b.readInt()
        o['name'] = enum_('AchieveGroupName', b.readInt())
        _loc3_ = b.readInt()
        o['rewards'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['rewards'][_loc4_] = self.read_ru_bdirect_overkings_dto_chars_achieve_RewardDto({'_t': 'RewardDto'},b)
            _loc4_ += 1
        o['text'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chars_achieve_RewardDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['damps'] = b.readInt()
        o['fabled'] = b.readInt()
        o['godlike'] = b.readInt()
        o['legendary'] = b.readInt()
        o['level'] = b.readInt()
        o['requiredAchievePoints'] = b.readInt()
        _loc3_ = b.readInt()
        o['stats'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['stats'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
            _loc4_ += 1
        o['text'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chars_events_CharEvent(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['balance'] = b.readLong()
        if b.readByte() == 1:
            o['balanceDelta'] = b.readLong()
        o['becameEnabledForPvP'] = b.readByte() == 1
        if b.readByte() == 1:
            o['expDelta'] = b.readLong()
        if b.readByte() == 1:
            o['finishNPCName'] = b.readString()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemIds'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemIds'][_loc4_] = b.readLong()
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['items'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['items'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            o['level'] = b.readInt()
        if b.readByte() == 1:
            o['moneySource'] = b.readInt()
        if b.readByte() == 1:
            o['moneySourceValue'] = b.readDouble()
        if b.readByte() == 1:
            o['nextLevelExpirience'] = b.readLong()
        if b.readByte() == 1:
            o['objectivePrototype'] = (self.read(b))
        if b.readByte() == 1:
            o['objectiveStatus'] = self.read_ru_bdirect_overkings_dto_quests_objectives_QuestObjectiveStatus({'_t': 'QuestObjectiveStatus'},b)
        if b.readByte() == 1:
            o['prevLevelExpirience'] = b.readLong()
        if b.readByte() == 1:
            o['pvp'] = self.read_ru_bdirect_overkings_dto_chars_events_CharEventRating({'_t': 'CharEventRating'},b)
        if b.readByte() == 1:
            o['questName'] = b.readString()
        if b.readByte() == 1:
            o['questPrototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['questStatus'] = enum_('QuestStatus', b.readInt())
        if b.readByte() == 1:
            o['stats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        if b.readByte() == 1:
            o['statusPointsDelta'] = b.readLong()
        if b.readByte() == 1:
            o['tax'] = b.readLong()
        o['type'] = enum_('CharEventType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_chars_events_CharEventRating(self, o, b):
        o['currentRankPoints'] = b.readDouble()
        o['maxRankPoints'] = b.readLong()
        if b.readByte() == 1:
            o['neededLevelForRatingGain'] = b.readInt()
        o['newMaxPvPLevel'] = b.readByte() == 1
        o['pvpLevel'] = b.readInt()
        o['rankForItems'] = b.readInt()
        o['rankForItemsUntil'] = b.readLong()
        o['ratingPointsDelta'] = b.readDouble()
        return o

    def read_ru_bdirect_overkings_dto_chat_AbstractChannelIdDto(self, o, b):
        return o

    def read_ru_bdirect_overkings_dto_chat_BattlefieldChannelIdDto(self, o, b):
        o['charId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chat_BattlefieldMessage(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['notify'] = (self.read(b))
        _loc3_ = b.readInt()
        o['users'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['users'][_loc4_] = self.read_ru_bdirect_overkings_dto_chat_BattlefieldUser({'_t': 'BattlefieldUser'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_chat_BattlefieldUser(self, o, b):
        o['id'] = b.readLong()
        if b.readByte() == 1:
            o['monsterPrototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chat_ChannelLocator(self, o, b):
        if b.readByte() == 1:
            o['id'] = b.readString()
        o['type'] = enum_('ChannelType2', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_chat_ChannelUser(self, o, b):
        o['clazz'] = enum_('CharClass', b.readInt())
        o['id'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        o['info'] = self.read_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo({'_t': 'OnlineCharacterInfo'},b)
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chat_ChatChannelDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['channelLocator'] = self.read_ru_bdirect_overkings_dto_chat_ChannelLocator({'_t': 'ChannelLocator'},b)
        _loc3_ = b.readInt()
        o['history'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['history'][_loc4_] = self.read_ru_bdirect_overkings_dto_chat_ChatMessage({'_t': 'ChatMessage'},b)
            _loc4_ += 1
        o['subChannelsCount'] = b.readInt()
        o['subId'] = b.readInt()
        _loc3_ = b.readInt()
        o['users'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['users'][_loc4_] = self.read_ru_bdirect_overkings_dto_chat_ChannelUser({'_t': 'ChannelUser'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_chat_ChatHistoryData(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['charNames'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['charNames'][_loc4_] = b.readString()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['monsterPrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['monsterPrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['monsterUnitIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['monsterUnitIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['notifies'] = self.readList(b)
        _loc3_ = b.readInt()
        o['userUnitIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['userUnitIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_chat_ChatMessage(self, o, b):
        if b.readByte() == 1:
            o['battlefieldMessage'] = self.read_ru_bdirect_overkings_dto_chat_BattlefieldMessage({'_t': 'BattlefieldMessage'},b)
        o['broadcast'] = b.readByte() == 1
        o['deleted'] = b.readByte() == 1
        if b.readByte() == 1:
            o['fromCharId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        if b.readByte() == 1:
            o['fromCharName'] = b.readString()
        o['fromDealer'] = b.readByte() == 1
        o['inBold'] = b.readByte() == 1
        if b.readByte() == 1:
            o['text'] = b.readString()
        o['timestamp'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chat_CommunityChannelIdDto(self, o, b):
        o['communityId'] = b.readLong()
        o['subId'] = b.readInt()
        o['type'] = enum_('ChannelType2', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_chat_CustodiansChannelIdDto(self, o, b):
        return o

    def read_ru_bdirect_overkings_dto_chat_DirtyLanguageChannelIdDto(self, o, b):
        return o

    def read_ru_bdirect_overkings_dto_chat_ExternalAccountPrivateChannelIdDto(self, o, b):
        o['greaterExternalId'] = b.readString()
        o['lesserExternalId'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chat_ForbiddenChannelIdDto(self, o, b):
        return o

    def read_ru_bdirect_overkings_dto_chat_HelpChannelIdDto(self, o, b):
        o['subId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo(self, o, b):
        if b.readByte() == 1:
            o['badgeId'] = b.readLong()
        if b.readByte() == 1:
            o['bossDropLockedUntil'] = b.readLong()
        o['charPower'] = b.readInt()
        if b.readByte() == 1:
            o['clanInfo'] = self.read_ru_bdirect_overkings_dto_clans_ClanInfoLite({'_t': 'ClanInfoLite'},b)
        o['dealer'] = b.readByte() == 1
        o['isCustodian'] = b.readByte() == 1
        o['isUnderscored'] = b.readByte() == 1
        o['level'] = b.readInt()
        o['pvpLevel'] = b.readInt()
        o['socialLink'] = self.read_ru_bdirect_overkings_dto_social_ServerSocialLink({'_t': 'ServerSocialLink'},b)
        return o

    def read_ru_bdirect_overkings_dto_chat_PrivateChannelIdDto(self, o, b):
        o['greaterUserId'] = b.readLong()
        o['lesserUserId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_chat_PublicCommonChannelIdDto(self, o, b):
        return o

    def read_ru_bdirect_overkings_dto_chat_PublicLfGChannelIdDto(self, o, b):
        return o

    def read_ru_bdirect_overkings_dto_chat_PublicTradeChannelIdDto(self, o, b):
        return o

    def read_ru_bdirect_overkings_dto_chat_SeparatedChannelIdDto(self, o, b):
        o['id'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_chat_TournamentChannelIdDto(self, o, b):
        o['id'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_clans_ClanAwardOwner(self, o, b):
        o['award'] = enum_('ClanAwardName', b.readInt())
        o['clanName'] = self.read_ru_bdirect_overkings_dto_clans_ClanNameInfo({'_t': 'ClanNameInfo'},b)
        return o

    def read_ru_bdirect_overkings_dto_clans_ClanInfoLite(self, o, b):
        o['clanId'] = b.readLong()
        if b.readByte() == 1:
            o['emblemId'] = b.readInt()
        o['level'] = b.readInt()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_clans_ClanLevelDto(self, o, b):
        o['bankSlotsDelta'] = b.readInt()
        o['diamondPrice'] = b.readLong()
        o['level'] = b.readInt()
        o['maxSize'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_clans_ClanMemberInfo(self, o, b):
        o['clanInfo'] = self.read_ru_bdirect_overkings_dto_clans_PublicClanInfo({'_t': 'PublicClanInfo'},b)
        o['joinTimestamp'] = b.readLong()
        o['role'] = self.read_ru_bdirect_overkings_dto_clans_ClanRoleDto({'_t': 'ClanRoleDto'},b)
        return o

    def read_ru_bdirect_overkings_dto_clans_ClanMembersListItem(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['charId'] = b.readLong()
        o['charName'] = b.readString()
        o['clazz'] = enum_('CharClass', b.readInt())
        if b.readByte() == 1:
            o['diamondTax'] = b.readInt()
        o['level'] = b.readInt()
        o['locationId'] = b.readLong()
        o['online'] = b.readByte() == 1
        o['roleId'] = b.readLong()
        _loc3_ = b.readInt()
        o['weeklyDiamondFees'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['weeklyDiamondFees'][_loc4_] = b.readLong()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_clans_ClanNameInfo(self, o, b):
        o['id'] = b.readLong()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_clans_ClanRoleDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['clanId'] = b.readLong()
        if b.readByte() == 1:
            o['description'] = b.readString()
        o['id'] = b.readLong()
        if b.readByte() == 1:
            o['name'] = b.readString()
        _loc3_ = b.readInt()
        o['permissions'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['permissions'][_loc4_] = enum_('ClanPermission', b.readInt())
            _loc4_ += 1
        o['roleType'] = enum_('ClanRoleType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_clans_PublicClanInfo(self, o, b):
        o['clanId'] = b.readLong()
        o['currentSize'] = b.readInt()
        o['description'] = b.readString()
        if b.readByte() == 1:
            o['emblemId'] = b.readInt()
        o['leaderCharId'] = b.readLong()
        o['leaderName'] = b.readString()
        o['level'] = b.readInt()
        o['maxSize'] = b.readInt()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_cluster_AbstractInvokeMethodCommand(self, o, b):
        o['arguments'] = self.readList(b)
        o['methodId'] = self.read_ru_bdirect_overkings_dto_cluster_GlobalMethodId({'_t': 'GlobalMethodId'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_cluster_B2CInvocationResult(self, o, b):
        o['error'] = b.readByte() == 1
        o['replyOn'] = b.readInt()
        if b.readByte() == 1:
            o['result'] = (self.read(b))
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_cluster_B2CInvokeMethodCommand(self, o, b):
        o['arguments'] = self.readList(b)
        o['methodId'] = self.read_ru_bdirect_overkings_dto_cluster_GlobalMethodId({'_t': 'GlobalMethodId'},b)
        o['seqId'] = b.readInt()
        o['type'] = enum_('InvocationType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_cluster_C2BInvokeMethodCommand(self, o, b):
        o['arguments'] = self.readList(b)
        o['methodId'] = self.read_ru_bdirect_overkings_dto_cluster_GlobalMethodId({'_t': 'GlobalMethodId'},b)
        o['seqId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_cluster_GlobalMethodId(self, o, b):
        o['interfaceId'] = b.readInt()
        o['methodId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_craft_BonusRecipe(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['bonusId'] = b.readLong()
        _loc3_ = b.readInt()
        o['fixedStats'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['fixedStats'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['materials'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['materials'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['variableStats'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['variableStats'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_StatVariation({'_t': 'StatVariation'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_craft_CraftResult(self, o, b):
        o['craftPoints'] = b.readInt()
        o['discoveredNewRecipe'] = b.readByte() == 1
        o['newProfessionLevel'] = b.readInt()
        o['replyTimestamp'] = b.readLong()
        o['success'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_craft_DisassemblableConfig(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['items'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['items'][_loc4_] = self.read_ru_bdirect_overkings_dto_craft_DisassemblableItem({'_t': 'DisassemblableItem'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_craft_DisassemblableItem(self, o, b):
        if b.readByte() == 1:
            o['disassembleCost'] = b.readInt()
        o['itemId'] = b.readLong()
        o['minimalSkill'] = b.readInt()
        o['professionSkill'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_craft_DisassembleResult(self, o, b):
        o['craftPoints'] = b.readInt()
        if b.readByte() == 1:
            o['gainedItems'] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantities({'_t': 'PrototypeQuantities'},b)
        if b.readByte() == 1:
            o['mailedItems'] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantities({'_t': 'PrototypeQuantities'},b)
        return o

    def read_ru_bdirect_overkings_dto_craft_Recipe(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['bonusRecipes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['bonusRecipes'][_loc4_] = self.read_ru_bdirect_overkings_dto_craft_BonusRecipe({'_t': 'BonusRecipe'},b)
            _loc4_ += 1
        o['craftPoints'] = b.readInt()
        o['isLearned'] = b.readByte() == 1
        o['isOneTime'] = b.readByte() == 1
        o['itemPrototypeId'] = b.readLong()
        _loc3_ = b.readInt()
        o['materials'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['materials'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
            _loc4_ += 1
        o['mayIncreaseSkill'] = b.readByte() == 1
        o['skillLevel'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_craft_RecipesPage(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        _loc3_ = b.readInt()
        o['recipes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['recipes'][_loc4_] = self.read_ru_bdirect_overkings_dto_craft_Recipe({'_t': 'Recipe'},b)
            _loc4_ += 1
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_exchange_ExchangeCategory(self, o, b):
        o['id'] = b.readLong()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_exchange_ExchangeInstantOrderResult(self, o, b):
        if b.readByte() == 1:
            o['price'] = b.readLong()
        if b.readByte() == 1:
            o['quantity'] = b.readInt()
        if b.readByte() == 1:
            o['shopPrice'] = b.readLong()
        o['success'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDto(self, o, b):
        if b.readByte() == 1:
            o['bestSellPrice'] = b.readLong()
        if b.readByte() == 1:
            o['lastDealPrice'] = b.readLong()
        o['prototypeId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDtosPage(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['pageSize'] = b.readInt()
        _loc3_ = b.readInt()
        o['summaries'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['summaries'][_loc4_] = self.read_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDto({'_t': 'ExchangeItemSummaryDto'},b)
            _loc4_ += 1
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_exchange_ExchangeOrderBook(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['buyEntries'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['buyEntries'][_loc4_] = self.read_ru_bdirect_overkings_dto_exchange_ExchangeOrderBookEntry({'_t': 'ExchangeOrderBookEntry'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['lastDealPrice'] = b.readLong()
        _loc3_ = b.readInt()
        o['sellEntries'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['sellEntries'][_loc4_] = self.read_ru_bdirect_overkings_dto_exchange_ExchangeOrderBookEntry({'_t': 'ExchangeOrderBookEntry'},b)
            _loc4_ += 1
        o['version'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_exchange_ExchangeOrderBookEntry(self, o, b):
        o['price'] = b.readLong()
        o['quantity'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_exchange_ExchangeOrderDto(self, o, b):
        o['availableQuantity'] = b.readInt()
        o['id'] = b.readLong()
        if b.readByte() == 1:
            o['millisTillExpiration'] = b.readLong()
        o['price'] = b.readLong()
        o['prototypeId'] = b.readLong()
        o['totalQuantity'] = b.readInt()
        o['type'] = enum_('ExchangeOrderType', b.readByte())
        return o

    def read_ru_bdirect_overkings_dto_exchange_ExchangeOrderDtosPage(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['orders'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['orders'][_loc4_] = self.read_ru_bdirect_overkings_dto_exchange_ExchangeOrderDto({'_t': 'ExchangeOrderDto'},b)
            _loc4_ += 1
        o['pageId'] = b.readInt()
        o['pageSize'] = b.readInt()
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_exchange_ExchangeOrderPrice(self, o, b):
        if b.readByte() == 1:
            o['price'] = b.readLong()
        if b.readByte() == 1:
            o['quantity'] = b.readInt()
        if b.readByte() == 1:
            o['shopPrice'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_fort_CastleFortLevel(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['gatesBonus'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['gatesBonus'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
            _loc4_ += 1
        o['level'] = b.readInt()
        _loc3_ = b.readInt()
        o['membersBonus'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['membersBonus'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_fort_CastleFortState(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['actingGuardLevel'] = self.read_ru_bdirect_overkings_dto_fort_CastleGuardLevel({'_t': 'CastleGuardLevel'},b)
        _loc3_ = b.readInt()
        o['bankState'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['bankState'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
            _loc4_ += 1
        o['currentGuardLevel'] = self.read_ru_bdirect_overkings_dto_fort_CastleGuardLevel({'_t': 'CastleGuardLevel'},b)
        o['currentLevel'] = self.read_ru_bdirect_overkings_dto_fort_CastleFortLevel({'_t': 'CastleFortLevel'},b)
        o['guardEnabled'] = b.readByte() == 1
        o['maxLevel'] = b.readInt()
        if b.readByte() == 1:
            o['nextGuardLevel'] = self.read_ru_bdirect_overkings_dto_fort_CastleGuardLevel({'_t': 'CastleGuardLevel'},b)
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['nextGuardLevelPrice'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['nextGuardLevelPrice'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            o['nextLevel'] = self.read_ru_bdirect_overkings_dto_fort_CastleFortLevel({'_t': 'CastleFortLevel'},b)
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['nextLevelPrice'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['nextLevelPrice'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
                _loc4_ += 1
        _loc3_ = b.readInt()
        o['resourcePoints'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['resourcePoints'][_loc4_] = self.read_ru_bdirect_overkings_dto_fort_ResourcePointState({'_t': 'ResourcePointState'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_fort_CastleGuardLevel(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['count'] = b.readInt()
        o['level'] = b.readInt()
        o['power'] = b.readDouble()
        _loc3_ = b.readInt()
        o['upkeep'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['upkeep'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_fort_ResourcePointLevel(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['characterBonus'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['characterBonus'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
            _loc4_ += 1
        o['level'] = b.readInt()
        _loc3_ = b.readInt()
        o['production'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['production'][_loc4_] = self.read_ru_bdirect_overkings_dto_fort_ResourceQuantity({'_t': 'ResourceQuantity'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_fort_ResourcePointState(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['captured'] = b.readByte() == 1
        o['id'] = b.readLong()
        o['kind'] = enum_('ResourcePointKind', b.readInt())
        o['level'] = b.readInt()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['levels'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['levels'][_loc4_] = self.read_ru_bdirect_overkings_dto_fort_ResourcePointLevel({'_t': 'ResourcePointLevel'},b)
                _loc4_ += 1
        o['maxLevel'] = b.readInt()
        o['name'] = b.readString()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['nextLevelPrice'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['nextLevelPrice'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['productivities'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['productivities'][_loc4_] = self.read_ru_bdirect_overkings_dto_fort_ResourceProductivity({'_t': 'ResourceProductivity'},b)
                _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_fort_ResourceProductivity(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['level'] = b.readInt()
        o['maxLevel'] = b.readInt()
        o['prototypeId'] = b.readLong()
        o['quantity'] = b.readDouble()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['upgradePrice'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['upgradePrice'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
                _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_fort_ResourceQuantity(self, o, b):
        o['amount'] = b.readDouble()
        o['prototypeId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['restrictedGroups'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['restrictedGroups'][_loc4_] = enum_('InteractionsRestrictionGroup', b.readInt())
            _loc4_ += 1
        o['type'] = enum_('InteractionType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_items_AbstractItemPrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['assumedCharPower'] = b.readInt()
        o['bonusable'] = b.readByte() == 1
        o['charClassMask'] = b.readInt()
        o['forExchange'] = b.readByte() == 1
        if b.readByte() == 1:
            o['handItemType'] = enum_('HandItemType', b.readInt())
        o['iconId'] = b.readLong()
        if b.readByte() == 1:
            o['itemSetId'] = b.readLong()
        o['maxDurability'] = b.readInt()
        o['maxInStack'] = b.readInt()
        if b.readByte() == 1:
            o['maxLevel'] = b.readInt()
        if b.readByte() == 1:
            o['miniIconId'] = b.readLong()
        if b.readByte() == 1:
            o['minimalClanLevel'] = b.readInt()
        o['minimalLevel'] = b.readInt()
        if b.readByte() == 1:
            o['minimalRank'] = b.readInt()
        o['prototypeId'] = b.readLong()
        o['rarity'] = enum_('ItemRarity', b.readInt())
        if b.readByte() == 1:
            o['requiredForProfessionsMask'] = b.readInt()
        o['requiresReceipt'] = b.readByte() == 1
        if b.readByte() == 1:
            o['sellStatusPrice'] = b.readDouble()
        o['slotType'] = enum_('SlotType', b.readInt())
        o['statOp'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        o['tier'] = enum_('ItemTier', b.readInt())
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['unlockServices'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['unlockServices'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceDescription({'_t': 'ServiceDescription'},b)
                _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_items_BaggedItem(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['bagId'] = b.readLong()
        o['bagOrder'] = b.readInt()
        if b.readByte() == 1:
            o['childContainerId'] = b.readLong()
        o['count'] = b.readInt()
        o['creationTime'] = b.readLong()
        o['durability'] = b.readInt()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemBonusInstances'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemBonusInstances'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_ItemBonusInstance({'_t': 'ItemBonusInstance'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemBonuses'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemBonuses'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemBonus({'_t': 'ItemBonus'},b)
                _loc4_ += 1
        o['itemId'] = b.readLong()
        o['minLevel'] = b.readInt()
        o['prototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['stats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        return o

    def read_ru_bdirect_overkings_dto_items_ContainerDiff(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['capacity'] = b.readLong()
        _loc3_ = b.readInt()
        o['changedSlots'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['changedSlots'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_BaggedItem({'_t': 'BaggedItem'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['clearedSlots'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['clearedSlots'][_loc4_] = b.readInt()
            _loc4_ += 1
        o['containerId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_items_ContainersDiff(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['containers'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['containers'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ContainerDiff({'_t': 'ContainerDiff'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['deleted'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['deleted'][_loc4_] = b.readLong()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_items_InventoryState(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['abilitiesBagsContainerId'] = b.readLong()
        o['bagsContainerId'] = b.readLong()
        _loc3_ = b.readInt()
        o['containers'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['containers'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ContainerDiff({'_t': 'ContainerDiff'},b)
            _loc4_ += 1
        o['equipmentContainerId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_items_ItemBonus(self, o, b):
        o['positive'] = b.readByte() == 1
        o['stats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        return o

    def read_ru_bdirect_overkings_dto_items_ItemEssential(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['count'] = b.readInt()
        o['durability'] = b.readInt()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemBonusInstances'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemBonusInstances'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_ItemBonusInstance({'_t': 'ItemBonusInstance'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemBonuses'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemBonuses'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemBonus({'_t': 'ItemBonus'},b)
                _loc4_ += 1
        o['minLevel'] = b.readInt()
        o['prototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['stats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        return o

    def read_ru_bdirect_overkings_dto_items_ItemInstance(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['count'] = b.readInt()
        o['creationTime'] = b.readLong()
        o['durability'] = b.readInt()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemBonusInstances'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemBonusInstances'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_ItemBonusInstance({'_t': 'ItemBonusInstance'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemBonuses'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemBonuses'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemBonus({'_t': 'ItemBonus'},b)
                _loc4_ += 1
        o['itemId'] = b.readLong()
        o['minLevel'] = b.readInt()
        o['prototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['stats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        return o

    def read_ru_bdirect_overkings_dto_items_ItemPrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['assumedCharPower'] = b.readInt()
        o['bonusable'] = b.readByte() == 1
        o['charClassMask'] = b.readInt()
        o['deleted'] = b.readByte() == 1
        if b.readByte() == 1:
            o['desc'] = b.readString()
        if b.readByte() == 1:
            o['descImage'] = b.readLong()
        o['forExchange'] = b.readByte() == 1
        if b.readByte() == 1:
            o['handItemType'] = enum_('HandItemType', b.readInt())
        o['iconId'] = b.readLong()
        if b.readByte() == 1:
            o['itemSetId'] = b.readLong()
        o['maxDurability'] = b.readInt()
        o['maxInStack'] = b.readInt()
        if b.readByte() == 1:
            o['maxLevel'] = b.readInt()
        if b.readByte() == 1:
            o['miniIconId'] = b.readLong()
        if b.readByte() == 1:
            o['minimalClanLevel'] = b.readInt()
        o['minimalLevel'] = b.readInt()
        if b.readByte() == 1:
            o['minimalRank'] = b.readInt()
        o['name'] = b.readString()
        o['prototypeId'] = b.readLong()
        o['rarity'] = enum_('ItemRarity', b.readInt())
        if b.readByte() == 1:
            o['requiredForProfessionsMask'] = b.readInt()
        o['requiresReceipt'] = b.readByte() == 1
        o['sellPrice'] = b.readDouble()
        if b.readByte() == 1:
            o['sellStatusPrice'] = b.readDouble()
        o['slotType'] = enum_('SlotType', b.readInt())
        o['statOp'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        o['tier'] = enum_('ItemTier', b.readInt())
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['unlockServices'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['unlockServices'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceDescription({'_t': 'ServiceDescription'},b)
                _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_items_ItemSet(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['bonuses'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['bonuses'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemSetBonus({'_t': 'ItemSetBonus'},b)
                _loc4_ += 1
        o['charClassMask'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['itemPrototypeIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['itemPrototypeIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['name'] = b.readString()
        if b.readByte() == 1:
            o['rarity'] = enum_('ItemRarity', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_items_ItemSetBonus(self, o, b):
        o['quantity'] = b.readInt()
        if b.readByte() == 1:
            o['rank'] = b.readInt()
        o['stats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        return o

    def read_ru_bdirect_overkings_dto_items_ItemSetGroup(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['itemSetIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['itemSetIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['level'] = b.readInt()
        o['rarity'] = enum_('ItemRarity', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_items_PrototypeQuantities(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['value'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['value'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_items_PrototypeQuantity(self, o, b):
        o['prototypeId'] = b.readLong()
        o['quantity'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_items_SharpenPrice(self, o, b):
        o['currentLevel'] = b.readInt()
        o['diamonds'] = self.read_ru_bdirect_overkings_dto_shop_ShopPrice({'_t': 'ShopPrice'},b)
        o['platinum'] = self.read_ru_bdirect_overkings_dto_shop_ShopPrice({'_t': 'ShopPrice'},b)
        o['validUntil'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_levelup_ImmolateBuff(self, o, b):
        o['id'] = b.readLong()
        o['rangeIndex'] = b.readInt()
        o['rangePercent'] = b.readDouble()
        return o

    def read_ru_bdirect_overkings_dto_levelup_ImmolateBuffConfig(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['actionTimes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['actionTimes'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['id'] = b.readLong()
        o['statKey'] = self.read_ru_bdirect_overkings_dto_stats_StatKey({'_t': 'StatKey'},b)
        _loc3_ = b.readInt()
        o['statVariations'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['statVariations'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_StatVariation({'_t': 'StatVariation'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_levelup_ImmolateItemsGroup(self, o, b):
        o['iconId'] = b.readLong()
        o['id'] = b.readLong()
        o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_levelup_ImmolationConfig(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['buffs'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['buffs'][_loc4_] = self.read_ru_bdirect_overkings_dto_levelup_ImmolateBuffConfig({'_t': 'ImmolateBuffConfig'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['itemGroups'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['itemGroups'][_loc4_] = self.read_ru_bdirect_overkings_dto_levelup_ImmolateItemsGroup({'_t': 'ImmolateItemsGroup'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_levelup_ImmolationItemsConfig(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['immolatablePrototypes'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['immolatablePrototypes'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['immolationConfig'] = self.read_ru_bdirect_overkings_dto_levelup_ImmolationConfig({'_t': 'ImmolationConfig'},b)
        return o

    def read_ru_bdirect_overkings_dto_levelup_ImmolationRequest(self, o, b):
        o['activeBagId'] = b.readLong()
        if b.readByte() == 1:
            o['id'] = b.readLong()
        o['mode'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_levelup_ImmolationResult(self, o, b):
        if b.readByte() == 1:
            o['buffDuration'] = b.readLong()
        if b.readByte() == 1:
            o['experienceGain'] = b.readLong()
        if b.readByte() == 1:
            o['gainedItems'] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantities({'_t': 'PrototypeQuantities'},b)
        if b.readByte() == 1:
            o['mailedItems'] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantities({'_t': 'PrototypeQuantities'},b)
        if b.readByte() == 1:
            o['receivedBuff'] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
        return o

    def read_ru_bdirect_overkings_dto_levelup_ImmolationState(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['availableGroups'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['availableGroups'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['buffs'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['buffs'][_loc4_] = self.read_ru_bdirect_overkings_dto_levelup_ImmolateBuff({'_t': 'ImmolateBuff'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['experienceGainPercent'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_levelup_LevelUpInfo(self, o, b):
        if b.readByte() == 1:
            o['diamondPrice'] = b.readInt()
        if b.readByte() == 1:
            o['platinumPrice'] = b.readLong()
        if b.readByte() == 1:
            o['requiredPercent'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_mail_MailMessage(self, o, b):
        o['body'] = TextDto(self.read(b))
        if b.readByte() == 1:
            o['container'] = self.read_ru_bdirect_overkings_dto_items_ContainerDiff({'_t': 'ContainerDiff'},b)
        o['flags'] = b.readInt()
        o['id'] = b.readLong()
        o['money'] = b.readLong()
        if b.readByte() == 1:
            o['sourceCharId'] = b.readLong()
        if b.readByte() == 1:
            o['sourceName'] = b.readString()
        o['sourceType'] = enum_('MailMessageSourceType', b.readInt())
        o['subject'] = TextDto(self.read(b))
        o['time'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_mail_MailMessageLite(self, o, b):
        if b.readByte() == 1:
            o['firstItem'] = self.read_ru_bdirect_overkings_dto_items_ItemInstance({'_t': 'ItemInstance'},b)
        o['flags'] = b.readInt()
        o['id'] = b.readLong()
        o['money'] = b.readLong()
        if b.readByte() == 1:
            o['sourceCharId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        if b.readByte() == 1:
            o['sourceName'] = b.readString()
        o['sourceType'] = enum_('MailMessageSourceType', b.readInt())
        o['subject'] = TextDto(self.read(b))
        if b.readByte() == 1:
            o['ttl'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_pvp_AttackOfferDto(self, o, b):
        o['allowsGroup'] = b.readByte() == 1
        o['attackerId'] = b.readLong()
        o['defenderId'] = b.readLong()
        o['offerId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_pvp_AttackableCharacterDto(self, o, b):
        o['ambush'] = b.readByte() == 1
        o['charId'] = b.readLong()
        o['clazz'] = enum_('CharClass', b.readInt())
        o['info'] = self.read_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo({'_t': 'OnlineCharacterInfo'},b)
        o['name'] = b.readString()
        o['providesRating'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto(self, o, b):
        o['currentMaxAttackerLevel'] = b.readInt()
        o['defenderLevel'] = b.readInt()
        o['maxAttackerLevel'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_pvp_RegisterKillResult(self, o, b):
        o['registered'] = b.readByte() == 1
        o['statusMultiplier'] = b.readDouble()
        return o

    def read_ru_bdirect_overkings_dto_quests_ProfessionSkillReward(self, o, b):
        o['amount'] = b.readInt()
        o['profession'] = enum_('Profession', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_quests_QuestPrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['brief'] = b.readString()
        o['finishNPC'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        o['id'] = b.readLong()
        if b.readByte() == 1:
            o['location'] = self.read_ru_bdirect_overkings_dto_advmap_LocationInfo({'_t': 'LocationInfo'},b)
        o['name'] = b.readString()
        o['objectives'] = self.readList(b)
        _loc3_ = b.readInt()
        o['prerequisiteQuestIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['prerequisiteQuestIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['rewards'] = self.read_ru_bdirect_overkings_dto_quests_QuestRewards({'_t': 'QuestRewards'},b)
        o['startNPC'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        o['type'] = self.read_ru_bdirect_overkings_dto_quests_QuestType({'_t': 'QuestType'},b)
        return o

    def read_ru_bdirect_overkings_dto_quests_QuestRewards(self, o, b):
        if b.readByte() == 1:
            o['expirience'] = b.readLong()
        if b.readByte() == 1:
            o['item1'] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
        if b.readByte() == 1:
            o['item2'] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
        if b.readByte() == 1:
            o['money'] = b.readLong()
        if b.readByte() == 1:
            o['professionReward'] = self.read_ru_bdirect_overkings_dto_quests_ProfessionSkillReward({'_t': 'ProfessionSkillReward'},b)
        return o

    def read_ru_bdirect_overkings_dto_quests_QuestType(self, o, b):
        o['elite'] = b.readByte() == 1
        o['event'] = b.readByte() == 1
        o['group'] = b.readByte() == 1
        o['raid'] = b.readByte() == 1
        o['repeatable'] = b.readByte() == 1
        o['scenario'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_quests_QuestsListItem(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['acceptTime'] = b.readLong()
        o['availableAction'] = enum_('QuestAction', b.readInt())
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['objectives'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['objectives'][_loc4_] = self.read_ru_bdirect_overkings_dto_quests_objectives_QuestObjectiveStatus({'_t': 'QuestObjectiveStatus'},b)
                _loc4_ += 1
        o['questPrototype'] = self.read_ru_bdirect_overkings_dto_quests_QuestPrototype({'_t': 'QuestPrototype'},b)
        if b.readByte() == 1:
            o['remainedTime'] = b.readLong()
        o['status'] = enum_('QuestStatus', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_AbstractServiceQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_CaptureCastleQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_CaptureResourcePointQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_CollectMoneyQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_CollectQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        o['itemPrototypeId'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        if b.readByte() == 1:
            o['rarity'] = enum_('QuestRarity', b.readInt())
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_CollectStatusQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_EnterServiceQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_GainStatusQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_KillPlayerQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['battleKindMask'] = b.readInt()
        if b.readByte() == 1:
            o['charClass'] = enum_('CharClass', b.readInt())
        o['clanMember'] = b.readByte() == 1
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        if b.readByte() == 1:
            o['fixedLevel'] = b.readInt()
        if b.readByte() == 1:
            o['fixedPvPLevel'] = b.readInt()
        o['groupMember'] = b.readByte() == 1
        o['id'] = b.readLong()
        if b.readByte() == 1:
            o['locationId'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        if b.readByte() == 1:
            o['regionId'] = b.readLong()
        o['sameLevel'] = b.readByte() == 1
        o['samePvPLevel'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_KillQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        if b.readByte() == 1:
            o['difficultyLevel'] = enum_('DifficultyLevel', b.readInt())
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['monsterName'] = b.readString()
        o['monsterPrototypeId'] = b.readLong()
        o['quantity'] = b.readInt()
        if b.readByte() == 1:
            o['rarity'] = enum_('QuestRarity', b.readInt())
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_LinkSocialQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_PillageResourcePointQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_QuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_QuestObjectiveStatus(self, o, b):
        o['count'] = b.readInt()
        o['prototypeId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_SkirmishQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        o['threshold'] = b.readInt()
        o['type'] = enum_('SkirmishObjectiveType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_TournamentParticipateQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['id'] = b.readLong()
        o['junior'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        o['teamTypeOne'] = b.readByte() == 1
        o['teamTypeTwo'] = b.readByte() == 1
        o['unfair'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_TournamentQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['id'] = b.readLong()
        o['junior'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        o['teamTypeOne'] = b.readByte() == 1
        o['teamTypeTwo'] = b.readByte() == 1
        o['unfair'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_TournamentReachRoundQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['id'] = b.readLong()
        o['junior'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        o['round'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        o['teamTypeOne'] = b.readByte() == 1
        o['teamTypeTwo'] = b.readByte() == 1
        o['unfair'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_TournamentStandingQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['id'] = b.readLong()
        o['junior'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        o['standing'] = enum_('TournamentStanding', b.readByte())
        o['teamTypeOne'] = b.readByte() == 1
        o['teamTypeTwo'] = b.readByte() == 1
        o['unfair'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_TournamentWinRoundQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['id'] = b.readLong()
        o['junior'] = b.readByte() == 1
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quantity'] = b.readInt()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        o['teamTypeOne'] = b.readByte() == 1
        o['teamTypeTwo'] = b.readByte() == 1
        o['unfair'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_quests_objectives_UseQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['description'] = b.readString()
        if b.readByte() == 1:
            o['descriptionLocationId'] = b.readInt()
        o['id'] = b.readLong()
        _loc3_ = b.readInt()
        o['locationServiceIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['locationServiceIds'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['questObjectDescription'] = b.readString()
        o['questObjectId'] = b.readLong()
        _loc3_ = b.readInt()
        o['servicePointsIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['servicePointsIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_services_ServiceBindingPoint({'_t': 'ServiceBindingPoint'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig(self, o, b):
        o['autoAbilityIndex'] = b.readInt()
        o['prototypeIds'] = self.readMap(b)
        return o

    def read_ru_bdirect_overkings_dto_ratings_ArenaRatingEntry(self, o, b):
        o['charClass'] = enum_('CharClass', b.readInt())
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['clanName'] = b.readString()
        o['level'] = b.readInt()
        o['name'] = b.readString()
        o['rating'] = b.readInt()
        if b.readByte() == 1:
            o['reward'] = self.read_ru_bdirect_overkings_dto_ratings_ArenaRewardDto({'_t': 'ArenaRewardDto'},b)
        o['standing'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_ratings_ArenaRewardDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['index'] = b.readInt()
        _loc3_ = b.readInt()
        o['items'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['items'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
            _loc4_ += 1
        o['standing'] = b.readInt()
        o['type'] = enum_('StandingType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_ratings_CharacterAchieveRatingEntry(self, o, b):
        o['charClass'] = enum_('CharClass', b.readInt())
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['clanName'] = b.readString()
        o['level'] = b.readInt()
        o['name'] = b.readString()
        o['rating'] = b.readLong()
        o['standing'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_ratings_CharacterPvPRatingEntry(self, o, b):
        o['charClass'] = enum_('CharClass', b.readInt())
        o['charId'] = b.readLong()
        if b.readByte() == 1:
            o['clanName'] = b.readString()
        o['level'] = b.readInt()
        o['name'] = b.readString()
        o['rating'] = b.readDouble()
        o['standing'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_ratings_CharacterTournamentRatingEntry(self, o, b):
        if b.readByte() == 1:
            o['charClass'] = enum_('CharClass', b.readInt())
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        if b.readByte() == 1:
            o['clanName'] = b.readString()
        o['league'] = enum_('League', b.readByte())
        o['level'] = b.readInt()
        if b.readByte() == 1:
            o['name'] = b.readString()
        o['rating'] = b.readInt()
        o['standing'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_ratings_ClanRatingEntry(self, o, b):
        o['clanId'] = b.readLong()
        o['clanName'] = b.readString()
        o['rating'] = b.readLong()
        o['standing'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_ratings_RatingQuery(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['charClass'] = enum_('CharClass', b.readInt())
        o['clanNamePart'] = b.readString()
        o['fromLevel'] = b.readInt()
        o['namePart'] = b.readString()
        _loc3_ = b.readInt()
        o['sortFields'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['sortFields'][_loc4_] = enum_('RatingSortField', b.readInt())
            _loc4_ += 1
        o['sortOrder'] = b.readByte() == 1
        o['toLevel'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_relations_ClanRelationDto(self, o, b):
        o['relatedClan'] = self.read_ru_bdirect_overkings_dto_clans_PublicClanInfo({'_t': 'PublicClanInfo'},b)
        o['relationType'] = enum_('ClanRelationType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_relations_ClanRelations(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['incomingRelations'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['incomingRelations'][_loc4_] = self.read_ru_bdirect_overkings_dto_relations_ClanRelationDto({'_t': 'ClanRelationDto'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['relations'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['relations'][_loc4_] = self.read_ru_bdirect_overkings_dto_relations_ClanRelationDto({'_t': 'ClanRelationDto'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_relations_RelatedCharacter(self, o, b):
        o['charId'] = b.readLong()
        o['clazz'] = enum_('CharClass', b.readInt())
        if b.readByte() == 1:
            o['info'] = self.read_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo({'_t': 'OnlineCharacterInfo'},b)
        o['name'] = b.readString()
        o['type'] = enum_('CharRelationType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_services_InstanceId(self, o, b):
        o['id'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_services_ServiceBindingPoint(self, o, b):
        o['locationId'] = b.readInt()
        o['servicePoint'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_services_ServiceDescription(self, o, b):
        o['name'] = b.readString()
        o['serviceType'] = enum_('ServiceType', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_services_ServiceInfo(self, o, b):
        if b.readByte() == 1:
            o['captchaLevel'] = b.readInt()
        if b.readByte() == 1:
            o['hostInfo'] = self.read_ru_bdirect_overkings_dto_b2b_HostInfo({'_t': 'HostInfo'},b)
        o['serviceInstanceId'] = self.read_ru_bdirect_overkings_dto_services_ServiceInstanceId({'_t': 'ServiceInstanceId'},b)
        return o

    def read_ru_bdirect_overkings_dto_services_ServiceInstanceDescription(self, o, b):
        o['kind'] = enum_('BattlefieldKind', b.readInt())
        o['serviceInstanceId'] = self.read_ru_bdirect_overkings_dto_services_ServiceInstanceId({'_t': 'ServiceInstanceId'},b)
        return o

    def read_ru_bdirect_overkings_dto_services_ServiceInstanceId(self, o, b):
        o['instanceId'] = self.read_ru_bdirect_overkings_dto_services_InstanceId({'_t': 'InstanceId'},b)
        o['serviceId'] = self.read_lmbrd_core_ServiceId({'_t': 'ServiceId'},b)
        return o

    def read_ru_bdirect_overkings_dto_services_ServiceLock(self, o, b):
        o['difficulty'] = enum_('DifficultyLevel', b.readInt())
        o['unlock'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_shop_BuyBackSlotDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['count'] = b.readInt()
        o['currency'] = enum_('ShopCurrency', b.readInt())
        o['durability'] = b.readInt()
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemBonusInstances'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemBonusInstances'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_ItemBonusInstance({'_t': 'ItemBonusInstance'},b)
                _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['itemBonuses'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['itemBonuses'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemBonus({'_t': 'ItemBonus'},b)
                _loc4_ += 1
        o['itemId'] = b.readLong()
        o['minLevel'] = b.readInt()
        o['price'] = b.readLong()
        o['prototypeId'] = b.readLong()
        o['sellTime'] = b.readLong()
        if b.readByte() == 1:
            o['stats'] = self.read_ru_bdirect_overkings_dto_stats_StatOpContainer({'_t': 'StatOpContainer'},b)
        return o

    def read_ru_bdirect_overkings_dto_shop_ShopInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['charClasses'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['charClasses'][_loc4_] = enum_('CharClass', b.readInt())
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['levels'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['levels'][_loc4_] = b.readInt()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_shop_ShopPrice(self, o, b):
        o['currency'] = enum_('ShopCurrency', b.readInt())
        o['value'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_shop_ShopSlotDto(self, o, b):
        o['currency'] = enum_('ShopCurrency', b.readInt())
        o['defaultCount'] = b.readInt()
        o['durability'] = b.readInt()
        if b.readByte() == 1:
            o['outdatedPrice'] = b.readDouble()
        o['price'] = b.readDouble()
        o['prototypeId'] = b.readLong()
        if b.readByte() == 1:
            o['referencePlatinumPrice'] = b.readDouble()
        o['slotId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_shop_ShopSlotsSet(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['currency'] = enum_('ShopCurrency', b.readInt())
        if b.readByte() == 1:
            o['currencyPrototypeId'] = b.readLong()
        o['hidden'] = b.readByte() == 1
        if b.readByte() == 1:
            o['name'] = b.readString()
        if b.readByte() == 1:
            o['shopCategory'] = enum_('ShopCategory', b.readInt())
        _loc3_ = b.readInt()
        o['slots'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['slots'][_loc4_] = self.read_ru_bdirect_overkings_dto_shop_ShopSlotDto({'_t': 'ShopSlotDto'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_site_AuthToken(self, o, b):
        o['timestamp'] = b.readLong()
        o['token'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_social_ServerSocialLink(self, o, b):
        if b.readByte() == 1:
            o['data'] = self.read_ru_bdirect_overkings_dto_social_SocialData({'_t': 'SocialData'},b)
        o['enabled'] = b.readByte() == 1
        o['linked'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_social_SocialData(self, o, b):
        if b.readByte() == 1:
            o['age'] = b.readInt()
        if b.readByte() == 1:
            o['city'] = b.readString()
        if b.readByte() == 1:
            o['firstName'] = b.readString()
        if b.readByte() == 1:
            o['imageId'] = b.readString()
        o['sex'] = enum_('Sex', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_social_SocialLink(self, o, b):
        if b.readByte() == 1:
            o['data'] = self.read_ru_bdirect_overkings_dto_social_SocialData({'_t': 'SocialData'},b)
        return o

    def read_ru_bdirect_overkings_dto_stats_ItemBonusInstance(self, o, b):
        o['itemBonusId'] = b.readLong()
        o['slotCoeff'] = b.readDouble()
        o['value'] = b.readDouble()
        return o

    def read_ru_bdirect_overkings_dto_stats_Stat(self, o, b):
        o['key'] = self.read_ru_bdirect_overkings_dto_stats_StatKey({'_t': 'StatKey'},b)
        o['op'] = enum_('StatOperator', b.readInt())
        o['value'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_stats_StatBase(self, o, b):
        o['key'] = self.read_ru_bdirect_overkings_dto_stats_StatKey({'_t': 'StatKey'},b)
        o['op'] = enum_('StatOperator', b.readInt())
        o['value'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_stats_StatKey(self, o, b):
        o['statFirstName'] = enum_('StatFirstName', b.readInt())
        o['statSubName'] = enum_('StatSubName', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_stats_StatOpContainer(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['stats'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['stats'][_loc4_] = self.read_ru_bdirect_overkings_dto_stats_Stat({'_t': 'Stat'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_stats_StatVariation(self, o, b):
        o['key'] = self.read_ru_bdirect_overkings_dto_stats_StatKey({'_t': 'StatKey'},b)
        o['maxValue'] = b.readLong()
        o['minValue'] = b.readLong()
        o['op'] = enum_('StatOperator', b.readInt())
        return o

    def read_ru_bdirect_overkings_dto_stats_StatVariationInstance(self, o, b):
        o['slotCoeff'] = b.readDouble()
        o['statVariationId'] = b.readLong()
        o['statVariationValue'] = b.readDouble()
        return o

    def read_ru_bdirect_overkings_dto_system_ClientConfig(self, o, b):
        o['data'] = self.readByteArray(b)
        o['typeId'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_system_ClientGameConfig(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['enabledLocationIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['enabledLocationIds'][_loc4_] = b.readInt()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['exchangeCategories'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['exchangeCategories'][_loc4_] = self.read_ru_bdirect_overkings_dto_exchange_ExchangeCategory({'_t': 'ExchangeCategory'},b)
            _loc4_ += 1
        o['maxSharpnessLevel'] = b.readInt()
        o['profileGiftsEnabled'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_text_SimpleTextDto(self, o, b):
        o['value'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_text_SkirmishRewardTextDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['achieves'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['achieves'][_loc4_] = self.read_ru_bdirect_overkings_dto_arena_SkirmishAchieveDto({'_t': 'SkirmishAchieveDto'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['context'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['context'][_loc4_] = self.read_ru_bdirect_overkings_dto_text_TemplateTextDtoContextEntry({'_t': 'TemplateTextDtoContextEntry'},b)
            _loc4_ += 1
        o['templateResourceId'] = b.readString()
        o['winCount'] = b.readInt()
        _loc3_ = b.readInt()
        o['winReward'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['winReward'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_PrototypeQuantity({'_t': 'PrototypeQuantity'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_text_TemplateTextDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['context'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['context'][_loc4_] = self.read_ru_bdirect_overkings_dto_text_TemplateTextDtoContextEntry({'_t': 'TemplateTextDtoContextEntry'},b)
            _loc4_ += 1
        o['templateResourceId'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_text_TemplateTextDtoContextEntry(self, o, b):
        o['key'] = b.readString()
        o['type'] = enum_('TemplateTextValueType', b.readInt())
        o['value'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_text_TextDto(self, o, b):
        return o

    def read_ru_bdirect_overkings_dto_tournament_GlobalVotingId(self, o, b):
        o['serverId'] = self.read_ru_bdirect_overkings_dto_b2b_ServerId({'_t': 'ServerId'},b)
        o['votingId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_TournamentGame(self, o, b):
        o['autoResolve'] = b.readByte() == 1
        o['gameId'] = b.readLong()
        o['resolved'] = b.readByte() == 1
        o['team1'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentGameTeamState({'_t': 'TournamentGameTeamState'},b)
        o['team1won'] = b.readByte() == 1
        if b.readByte() == 1:
            o['team2'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentGameTeamState({'_t': 'TournamentGameTeamState'},b)
        return o

    def read_ru_bdirect_overkings_dto_tournament_TournamentGameId(self, o, b):
        o['gameId'] = b.readLong()
        o['roundId'] = b.readInt()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_TournamentGameResult(self, o, b):
        o['autoResolve'] = b.readByte() == 1
        o['gameId'] = b.readLong()
        o['team1score'] = b.readInt()
        o['team1won'] = b.readByte() == 1
        o['team2score'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_tournament_TournamentGameTeamState(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['charIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['charIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            o['name'] = b.readString()
        o['score'] = b.readInt()
        o['teamId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_TournamentJoinResult(self, o, b):
        o['millisTillStart'] = b.readLong()
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        return o

    def read_ru_bdirect_overkings_dto_tournament_TournamentLite(self, o, b):
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        return o

    def read_ru_bdirect_overkings_dto_tournament_TournamentName(self, o, b):
        o['name'] = b.readString()
        o['startTime'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_TournamentReminder(self, o, b):
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        if b.readByte() == 1:
            o['millisTillNextRound'] = b.readLong()
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        o['nextRoundNo'] = b.readInt()
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_TournamentRound(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['loosers'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['loosers'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_TournamentGame({'_t': 'TournamentGame'},b)
            _loc4_ += 1
        o['roundsCount'] = b.readInt()
        _loc3_ = b.readInt()
        o['winners'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['winners'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_TournamentGame({'_t': 'TournamentGame'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_tournament_b2b_LooseCountGroup(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['charIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['charIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
            _loc4_ += 1
        o['looseCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterConfigDto(self, o, b):
        o['character'] = self.read_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterDto({'_t': 'JuniorCharacterDto'},b)
        o['config'] = self.read_ru_bdirect_overkings_dto_tournament_config_JuniorConfigDto({'_t': 'JuniorConfigDto'},b)
        return o

    def read_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['autoUseItems'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['autoUseItems'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['consumables'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['consumables'][_loc4_] = b.readLong()
            _loc4_ += 1
        o['quickPanelConfig'] = self.read_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig({'_t': 'QuickPanelConfig'},b)
        return o

    def read_ru_bdirect_overkings_dto_tournament_config_JuniorConfigDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['autoUseItems'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['autoUseItems'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['bottles'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['bottles'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['buyingAbilities'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['buyingAbilities'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['consumables'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['consumables'][_loc4_] = b.readLong()
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['freeAbilities'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['freeAbilities'][_loc4_] = b.readLong()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_tournament_info_AbstractTournamentInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['joiningFee'] = b.readLong()
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        o['maxLevel'] = b.readInt()
        o['maxRating'] = b.readInt()
        o['minLevel'] = b.readInt()
        o['minRating'] = b.readInt()
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        _loc3_ = b.readInt()
        o['rewards'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['rewards'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_info_TournamentReward({'_t': 'TournamentReward'},b)
            _loc4_ += 1
        o['teamsCount'] = b.readInt()
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        return o

    def read_ru_bdirect_overkings_dto_tournament_info_FinishedTournamentInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['isParticipant'] = b.readByte() == 1
        o['joiningFee'] = b.readLong()
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        o['maxLevel'] = b.readInt()
        o['maxRating'] = b.readInt()
        o['minLevel'] = b.readInt()
        o['minRating'] = b.readInt()
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        _loc3_ = b.readInt()
        o['rewards'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['rewards'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_info_TournamentReward({'_t': 'TournamentReward'},b)
            _loc4_ += 1
        o['roundsCount'] = b.readInt()
        o['teamsCount'] = b.readInt()
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        return o

    def read_ru_bdirect_overkings_dto_tournament_info_OngoingTournamentInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['joiningFee'] = b.readLong()
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        if b.readByte() == 1:
            o['looseCount'] = b.readInt()
        o['maxLevel'] = b.readInt()
        o['maxRating'] = b.readInt()
        o['minLevel'] = b.readInt()
        o['minRating'] = b.readInt()
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        o['nextRoundStartTime'] = b.readLong()
        _loc3_ = b.readInt()
        o['rewards'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['rewards'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_info_TournamentReward({'_t': 'TournamentReward'},b)
            _loc4_ += 1
        o['roundsCount'] = b.readInt()
        o['teamsCount'] = b.readInt()
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        return o

    def read_ru_bdirect_overkings_dto_tournament_info_PreparingTournamentInfo(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['cooldownUntil'] = b.readLong()
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['joiningFee'] = b.readLong()
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        o['maxLevel'] = b.readInt()
        o['maxRating'] = b.readInt()
        o['minLevel'] = b.readInt()
        o['minRating'] = b.readInt()
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        o['nextRoundStartTime'] = b.readLong()
        _loc3_ = b.readInt()
        o['rewards'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['rewards'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_info_TournamentReward({'_t': 'TournamentReward'},b)
            _loc4_ += 1
        o['teamsCount'] = b.readInt()
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        return o

    def read_ru_bdirect_overkings_dto_tournament_info_TournamentReward(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['mayBeTakenByCharIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['mayBeTakenByCharIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
            _loc4_ += 1
        o['money'] = b.readLong()
        _loc3_ = b.readInt()
        o['options'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['options'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOptions({'_t': 'TournamentRewardItemOptions'},b)
            _loc4_ += 1
        o['standing'] = enum_('TournamentStanding', b.readByte())
        if b.readByte() == 1:
            o['winnerTeam'] = self.read_ru_bdirect_overkings_dto_tournament_team_TeamWithRewards({'_t': 'TeamWithRewards'},b)
        return o

    def read_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOption(self, o, b):
        o['item'] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
        o['optionId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOptions(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['options'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['options'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOption({'_t': 'TournamentRewardItemOption'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_tournament_info_TournamentRewardStatus(self, o, b):
        o['mayBeTaken'] = b.readByte() == 1
        o['standing'] = enum_('TournamentStanding', b.readByte())
        o['winnerTeam'] = self.read_ru_bdirect_overkings_dto_tournament_team_TeamWithRewards({'_t': 'TeamWithRewards'},b)
        return o

    def read_ru_bdirect_overkings_dto_tournament_list_AbstractTournamentsListItem(self, o, b):
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        o['teamsCount'] = b.readInt()
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_list_FinishedTournamentListItem(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        _loc3_ = b.readInt()
        o['rewards'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['rewards'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_list_TournamentRewardLite({'_t': 'TournamentRewardLite'},b)
            _loc4_ += 1
        o['teamsCount'] = b.readInt()
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_list_OngoingTournamentListItem(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        if b.readByte() == 1:
            o['looseCount'] = b.readInt()
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        _loc3_ = b.readInt()
        o['rewards'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['rewards'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_list_TournamentRewardLite({'_t': 'TournamentRewardLite'},b)
            _loc4_ += 1
        o['roundsCount'] = b.readInt()
        o['teamsCount'] = b.readInt()
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_list_PreparingTournamentListItem(self, o, b):
        if b.readByte() == 1:
            o['cooldownUntil'] = b.readLong()
        if b.readByte() == 1:
            o['factoryId'] = b.readLong()
        o['fair'] = b.readByte() == 1
        o['joiningFee'] = b.readLong()
        o['junior'] = b.readByte() == 1
        o['league'] = enum_('League', b.readByte())
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        o['teamsCount'] = b.readInt()
        o['teamsType'] = enum_('TournamentTeamType', b.readByte())
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_list_TournamentRewardLite(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['mayBeTakenByCharIds'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['mayBeTakenByCharIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
            _loc4_ += 1
        if b.readByte() == 1:
            _loc3_ = b.readInt()
            o['memberIds'] = Arr()
            _loc4_ = 0
            while _loc4_ < _loc3_:
                o['memberIds'][_loc4_] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
                _loc4_ += 1
        o['standing'] = enum_('TournamentStanding', b.readByte())
        return o

    def read_ru_bdirect_overkings_dto_tournament_notify_AbstractTournamentRoundStartNotify(self, o, b):
        o['nextRoundNo'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['timeTillNextRoundStart'] = b.readLong()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_notify_TournamentAnnouncedNotify(self, o, b):
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        return o

    def read_ru_bdirect_overkings_dto_tournament_notify_TournamentAutoWinNotify(self, o, b):
        o['nextRoundNo'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['timeTillNextRoundStart'] = b.readLong()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_notify_TournamentCooldownNotify(self, o, b):
        o['cooldown'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_notify_TournamentFinishNotify(self, o, b):
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        o['tournamentId'] = b.readLong()
        o['type'] = enum_('TournamentTeamType', b.readByte())
        o['winnerTeamName'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_tournament_notify_TournamentLeaveNotify(self, o, b):
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        if b.readByte() == 1:
            o['standing'] = enum_('TournamentStanding', b.readByte())
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_notify_TournamentRatingChangedNotify(self, o, b):
        o['newValue'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['oldValue'] = b.readInt()
        o['type'] = enum_('TournamentTeamType', b.readByte())
        return o

    def read_ru_bdirect_overkings_dto_tournament_notify_TournamentRoundStartNotify(self, o, b):
        o['nextRoundNo'] = b.readInt()
        if b.readByte() == 1:
            o['notifyTimestamp'] = b.readLong()
        o['timeTillNextRoundStart'] = b.readLong()
        o['tournamentId'] = b.readLong()
        return o

    def read_ru_bdirect_overkings_dto_tournament_notify_TournamentStartNotify(self, o, b):
        o['minutesTillStart'] = b.readInt()
        o['name'] = self.read_ru_bdirect_overkings_dto_tournament_TournamentName({'_t': 'TournamentName'},b)
        return o

    def read_ru_bdirect_overkings_dto_tournament_team_TeamDto(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['participants'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['participants'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_team_TeamParticipantDto({'_t': 'TeamParticipantDto'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_tournament_team_TeamParticipantDto(self, o, b):
        if b.readByte() == 1:
            o['charClass'] = enum_('CharClass', b.readInt())
        o['charId'] = self.read_ru_bdirect_overkings_dto_GlobalCharIdDto({'_t': 'GlobalCharIdDto'},b)
        if b.readByte() == 1:
            o['clanName'] = b.readString()
        o['leader'] = b.readByte() == 1
        o['level'] = b.readInt()
        if b.readByte() == 1:
            o['name'] = b.readString()
        return o

    def read_ru_bdirect_overkings_dto_tournament_team_TeamParticipantWithReward(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        _loc3_ = b.readInt()
        o['items'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['items'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemEssential({'_t': 'ItemEssential'},b)
            _loc4_ += 1
        o['money'] = b.readLong()
        o['participant'] = self.read_ru_bdirect_overkings_dto_tournament_team_TeamParticipantDto({'_t': 'TeamParticipantDto'},b)
        o['rewardReceived'] = b.readByte() == 1
        return o

    def read_ru_bdirect_overkings_dto_tournament_team_TeamWithRewards(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        if b.readByte() == 1:
            o['name'] = b.readString()
        _loc3_ = b.readInt()
        o['participants'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['participants'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_team_TeamParticipantWithReward({'_t': 'TeamParticipantWithReward'},b)
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_tournament_team_TeamsPage(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['pageSize'] = b.readInt()
        _loc3_ = b.readInt()
        o['teams'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['teams'][_loc4_] = self.read_ru_bdirect_overkings_dto_tournament_team_TeamDto({'_t': 'TeamDto'},b)
            _loc4_ += 1
        o['totalCount'] = b.readInt()
        return o

    def read_ru_bdirect_overkings_dto_trade_TradeProposition(self, o, b):
        _loc3_ = 0
        _loc4_ = 0
        o['money'] = b.readLong()
        _loc3_ = b.readInt()
        o['packedItems'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['packedItems'][_loc4_] = self.read_ru_bdirect_overkings_dto_items_ItemInstance({'_t': 'ItemInstance'},b)
            _loc4_ += 1
        _loc3_ = b.readInt()
        o['positions'] = Arr()
        _loc4_ = 0
        while _loc4_ < _loc3_:
            o['positions'][_loc4_] = b.readInt()
            _loc4_ += 1
        return o

    def read_ru_bdirect_overkings_dto_tunnel_TunnelPacket(self, o, b):
        o['command'] = b.readByte()
        if b.readByte() == 1:
            o['payLoad'] = (self.read(b))
        return o

    def read_ru_bdirect_overkings_dto_upgrade_ItemUpgradeInfo(self, o, b):
        o['diamondPrice'] = b.readInt()
        o['itemId'] = b.readLong()
        o['platinumPrice'] = b.readLong()
        o['targetPrototypeId'] = b.readLong()
        return o

    def read_lmbrd_zn_meta_InvocationType(self, o, b):
        _loc3_ = None
        return enum_('InvocationType', b.readInt())

    def read_ru_bdirect_overkings_cmd_battlefield_DuelResult(self, o, b):
        _loc3_ = None
        return enum_('DuelResult', b.readInt())

    def read_ru_bdirect_overkings_cmd_battlefield_ability_RuneType(self, o, b):
        _loc3_ = None
        return enum_('RuneType', b.readInt())

    def read_ru_bdirect_overkings_cmd_error_CommandError(self, o, b):
        _loc3_ = None
        return enum_('CommandError', b.readInt())

    def read_ru_bdirect_overkings_cmd_error_CommandErrorSubCode(self, o, b):
        _loc3_ = None
        return enum_('CommandErrorSubCode', b.readInt())

    def read_ru_bdirect_overkings_cmd_itemizer_ContainersFamily(self, o, b):
        _loc3_ = None
        return enum_('ContainersFamily', b.readInt())

    def read_ru_bdirect_overkings_cmd_proposals_ProposalResponseType(self, o, b):
        _loc3_ = None
        return enum_('ProposalResponseType', b.readInt())

    def read_ru_bdirect_overkings_cmd_services_ClientTopNotifyType(self, o, b):
        _loc3_ = None
        return enum_('ClientTopNotifyType', b.readInt())

    def read_ru_bdirect_overkings_dto_AccountSourceId(self, o, b):
        _loc3_ = None
        return enum_('AccountSourceId', b.readInt())

    def read_ru_bdirect_overkings_dto_ClientType(self, o, b):
        _loc3_ = None
        return enum_('ClientType', b.readInt())

    def read_ru_bdirect_overkings_dto_ClusterId(self, o, b):
        _loc3_ = None
        return enum_('ClusterId', b.readByte())

    def read_ru_bdirect_overkings_dto_account_AccountPermission(self, o, b):
        _loc3_ = None
        return enum_('AccountPermission', b.readInt())

    def read_ru_bdirect_overkings_dto_account_AccountRole(self, o, b):
        _loc3_ = None
        return enum_('AccountRole', b.readInt())

    def read_ru_bdirect_overkings_dto_admin_DampLevel(self, o, b):
        _loc3_ = None
        return enum_('DampLevel', b.readInt())

    def read_ru_bdirect_overkings_dto_admin_DampReason(self, o, b):
        _loc3_ = None
        return enum_('DampReason', b.readInt())

    def read_ru_bdirect_overkings_dto_advmap_CastleLocation(self, o, b):
        _loc3_ = None
        return enum_('CastleLocation', b.readInt())

    def read_ru_bdirect_overkings_dto_advmap_CastleStatus(self, o, b):
        _loc3_ = None
        return enum_('CastleStatus', b.readInt())

    def read_ru_bdirect_overkings_dto_advmap_PortalType(self, o, b):
        _loc3_ = None
        return enum_('PortalType', b.readInt())

    def read_ru_bdirect_overkings_dto_advmap_ResourcePointStatus(self, o, b):
        _loc3_ = None
        return enum_('ResourcePointStatus', b.readInt())

    def read_ru_bdirect_overkings_dto_advmap_TeleportKind(self, o, b):
        _loc3_ = None
        return enum_('TeleportKind', b.readInt())

    def read_ru_bdirect_overkings_dto_arena_ArenaState(self, o, b):
        _loc3_ = None
        return enum_('ArenaState', b.readInt())

    def read_ru_bdirect_overkings_dto_arena_SkirmishAchieveName(self, o, b):
        _loc3_ = None
        return enum_('SkirmishAchieveName', b.readInt())

    def read_ru_bdirect_overkings_dto_arena_SkirmishStatus(self, o, b):
        _loc3_ = None
        return enum_('SkirmishStatus', b.readInt())

    def read_ru_bdirect_overkings_dto_auction_AuctionLotBidStatus(self, o, b):
        _loc3_ = None
        return enum_('AuctionLotBidStatus', b.readInt())

    def read_ru_bdirect_overkings_dto_auction_AuctionLotTime(self, o, b):
        _loc3_ = None
        return enum_('AuctionLotTime', b.readInt())

    def read_ru_bdirect_overkings_dto_auction_AuctionSearchScope(self, o, b):
        _loc3_ = None
        return enum_('AuctionSearchScope', b.readInt())

    def read_ru_bdirect_overkings_dto_auction_AuctionSortField(self, o, b):
        _loc3_ = None
        return enum_('AuctionSortField', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_BattleKind(self, o, b):
        _loc3_ = None
        return enum_('BattleKind', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObjectType(self, o, b):
        _loc3_ = None
        return enum_('BattlefieldGroundObjectType', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_BattlefieldKind(self, o, b):
        _loc3_ = None
        return enum_('BattlefieldKind', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_BossPhaseKind(self, o, b):
        _loc3_ = None
        return enum_('BossPhaseKind', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_DifficultyActivatorKind(self, o, b):
        _loc3_ = None
        return enum_('DifficultyActivatorKind', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_DifficultyLevel(self, o, b):
        _loc3_ = None
        return enum_('DifficultyLevel', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_FixedGeoObjectRole(self, o, b):
        _loc3_ = None
        return enum_('FixedGeoObjectRole', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_LootingBet(self, o, b):
        _loc3_ = None
        return enum_('LootingBet', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_MonsterKind(self, o, b):
        _loc3_ = None
        return enum_('MonsterKind', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_MonsterSkill(self, o, b):
        _loc3_ = None
        return enum_('MonsterSkill', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_ProcActivationCause(self, o, b):
        _loc3_ = None
        return enum_('ProcActivationCause', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_UnitFocus(self, o, b):
        _loc3_ = None
        return enum_('UnitFocus', b.readInt())

    def read_ru_bdirect_overkings_dto_battlefield_UnitRelation(self, o, b):
        _loc3_ = None
        return enum_('UnitRelation', b.readInt())

    def read_ru_bdirect_overkings_dto_buffs_BuffGroupName(self, o, b):
        _loc3_ = None
        return enum_('BuffGroupName', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_CharClass(self, o, b):
        _loc3_ = None
        return enum_('CharClass', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_CharacterOperation(self, o, b):
        _loc3_ = None
        return enum_('CharacterOperation', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_HandItemType(self, o, b):
        _loc3_ = None
        return enum_('HandItemType', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_PatternType(self, o, b):
        _loc3_ = None
        return enum_('PatternType', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_SlotType(self, o, b):
        _loc3_ = None
        return enum_('SlotType', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_UniqueEventType(self, o, b):
        _loc3_ = None
        return enum_('UniqueEventType', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_VisualType(self, o, b):
        _loc3_ = None
        return enum_('VisualType', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_VisualTypeEffect(self, o, b):
        _loc3_ = None
        return enum_('VisualTypeEffect', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_achieve_AchieveGroupName(self, o, b):
        _loc3_ = None
        return enum_('AchieveGroupName', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_achieve_AchieveType(self, o, b):
        _loc3_ = None
        return enum_('AchieveType', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveKind(self, o, b):
        _loc3_ = None
        return enum_('ConcurrentAchieveKind', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveName(self, o, b):
        _loc3_ = None
        return enum_('ConcurrentAchieveName', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveName(self, o, b):
        _loc3_ = None
        return enum_('ProgressAchieveName', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_events_CharEventType(self, o, b):
        _loc3_ = None
        return enum_('CharEventType', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_events_CrisisEventType(self, o, b):
        _loc3_ = None
        return enum_('CrisisEventType', b.readInt())

    def read_ru_bdirect_overkings_dto_chars_events_ShopCategory(self, o, b):
        _loc3_ = None
        return enum_('ShopCategory', b.readInt())

    def read_ru_bdirect_overkings_dto_chat_ChannelType2(self, o, b):
        _loc3_ = None
        return enum_('ChannelType2', b.readInt())

    def read_ru_bdirect_overkings_dto_chat_JoinChannelResult(self, o, b):
        _loc3_ = None
        return enum_('JoinChannelResult', b.readInt())

    def read_ru_bdirect_overkings_dto_chat_SendMessageResult(self, o, b):
        _loc3_ = None
        return enum_('SendMessageResult', b.readInt())

    def read_ru_bdirect_overkings_dto_clans_ClanAwardName(self, o, b):
        _loc3_ = None
        return enum_('ClanAwardName', b.readInt())

    def read_ru_bdirect_overkings_dto_clans_ClanPermission(self, o, b):
        _loc3_ = None
        return enum_('ClanPermission', b.readInt())

    def read_ru_bdirect_overkings_dto_clans_ClanRoleType(self, o, b):
        _loc3_ = None
        return enum_('ClanRoleType', b.readInt())

    def read_ru_bdirect_overkings_dto_config_CapitalConfiguration(self, o, b):
        _loc3_ = None
        return enum_('CapitalConfiguration', b.readInt())

    def read_ru_bdirect_overkings_dto_exchange_ExchangeOrderDuration(self, o, b):
        _loc3_ = None
        return enum_('ExchangeOrderDuration', b.readByte())

    def read_ru_bdirect_overkings_dto_exchange_ExchangeOrderType(self, o, b):
        _loc3_ = None
        return enum_('ExchangeOrderType', b.readByte())

    def read_ru_bdirect_overkings_dto_interactions_InteractionType(self, o, b):
        _loc3_ = None
        return enum_('InteractionType', b.readInt())

    def read_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionGroup(self, o, b):
        _loc3_ = None
        return enum_('InteractionsRestrictionGroup', b.readInt())

    def read_ru_bdirect_overkings_dto_items_ContainerType(self, o, b):
        _loc3_ = None
        return enum_('ContainerType', b.readInt())

    def read_ru_bdirect_overkings_dto_items_CraftToolType(self, o, b):
        _loc3_ = None
        return enum_('CraftToolType', b.readInt())

    def read_ru_bdirect_overkings_dto_items_ItemBindingTime(self, o, b):
        _loc3_ = None
        return enum_('ItemBindingTime', b.readInt())

    def read_ru_bdirect_overkings_dto_items_ItemBindingType(self, o, b):
        _loc3_ = None
        return enum_('ItemBindingType', b.readInt())

    def read_ru_bdirect_overkings_dto_items_ItemPotionType(self, o, b):
        _loc3_ = None
        return enum_('ItemPotionType', b.readInt())

    def read_ru_bdirect_overkings_dto_items_ItemRarity(self, o, b):
        _loc3_ = None
        return enum_('ItemRarity', b.readInt())

    def read_ru_bdirect_overkings_dto_items_ItemTier(self, o, b):
        _loc3_ = None
        return enum_('ItemTier', b.readInt())

    def read_ru_bdirect_overkings_dto_items_Profession(self, o, b):
        _loc3_ = None
        return enum_('Profession', b.readInt())

    def read_ru_bdirect_overkings_dto_items_ProfileGiftSenderVisibility(self, o, b):
        _loc3_ = None
        return enum_('ProfileGiftSenderVisibility', b.readInt())

    def read_ru_bdirect_overkings_dto_items_ProfileGiftType(self, o, b):
        _loc3_ = None
        return enum_('ProfileGiftType', b.readInt())

    def read_ru_bdirect_overkings_dto_items_SharpenerType(self, o, b):
        _loc3_ = None
        return enum_('SharpenerType', b.readInt())

    def read_ru_bdirect_overkings_dto_mail_MailMessageFlag(self, o, b):
        _loc3_ = None
        return enum_('MailMessageFlag', b.readInt())

    def read_ru_bdirect_overkings_dto_mail_MailMessageSourceType(self, o, b):
        _loc3_ = None
        return enum_('MailMessageSourceType', b.readInt())

    def read_ru_bdirect_overkings_dto_platinum_PremiumAccountDuration(self, o, b):
        _loc3_ = None
        return enum_('PremiumAccountDuration', b.readInt())

    def read_ru_bdirect_overkings_dto_pvp_AttackPopupKind(self, o, b):
        _loc3_ = None
        return enum_('AttackPopupKind', b.readInt())

    def read_ru_bdirect_overkings_dto_quests_QuestAction(self, o, b):
        _loc3_ = None
        return enum_('QuestAction', b.readInt())

    def read_ru_bdirect_overkings_dto_quests_QuestStatus(self, o, b):
        _loc3_ = None
        return enum_('QuestStatus', b.readInt())

    def read_ru_bdirect_overkings_dto_quests_RewardQuality(self, o, b):
        _loc3_ = None
        return enum_('RewardQuality', b.readInt())

    def read_ru_bdirect_overkings_dto_quests_objectives_QuestRarity(self, o, b):
        _loc3_ = None
        return enum_('QuestRarity', b.readInt())

    def read_ru_bdirect_overkings_dto_quests_objectives_SkirmishObjectiveType(self, o, b):
        _loc3_ = None
        return enum_('SkirmishObjectiveType', b.readInt())

    def read_ru_bdirect_overkings_dto_ratings_RatingSortField(self, o, b):
        _loc3_ = None
        return enum_('RatingSortField', b.readInt())

    def read_ru_bdirect_overkings_dto_ratings_RatingType(self, o, b):
        _loc3_ = None
        return enum_('RatingType', b.readInt())

    def read_ru_bdirect_overkings_dto_ratings_StandingType(self, o, b):
        _loc3_ = None
        return enum_('StandingType', b.readInt())

    def read_ru_bdirect_overkings_dto_relations_CharRelationType(self, o, b):
        _loc3_ = None
        return enum_('CharRelationType', b.readInt())

    def read_ru_bdirect_overkings_dto_relations_ClanRelationType(self, o, b):
        _loc3_ = None
        return enum_('ClanRelationType', b.readInt())

    def read_ru_bdirect_overkings_dto_services_GiftServiceKind(self, o, b):
        _loc3_ = None
        return enum_('GiftServiceKind', b.readInt())

    def read_ru_bdirect_overkings_dto_services_NPCStatus(self, o, b):
        _loc3_ = None
        return enum_('NPCStatus', b.readInt())

    def read_ru_bdirect_overkings_dto_services_ResourcePointKind(self, o, b):
        _loc3_ = None
        return enum_('ResourcePointKind', b.readInt())

    def read_ru_bdirect_overkings_dto_services_ServiceExhaustion(self, o, b):
        _loc3_ = None
        return enum_('ServiceExhaustion', b.readInt())

    def read_ru_bdirect_overkings_dto_services_ServiceType(self, o, b):
        _loc3_ = None
        return enum_('ServiceType', b.readInt())

    def read_ru_bdirect_overkings_dto_shop_ShopCurrency(self, o, b):
        _loc3_ = None
        return enum_('ShopCurrency', b.readInt())

    def read_ru_bdirect_overkings_dto_shop_ShopKind(self, o, b):
        _loc3_ = None
        return enum_('ShopKind', b.readInt())

    def read_ru_bdirect_overkings_dto_site_AccountSecurityResult(self, o, b):
        _loc3_ = None
        return enum_('AccountSecurityResult', b.readInt())

    def read_ru_bdirect_overkings_dto_site_SiteAuthResultStatus(self, o, b):
        _loc3_ = None
        return enum_('SiteAuthResultStatus', b.readInt())

    def read_ru_bdirect_overkings_dto_social_Sex(self, o, b):
        _loc3_ = None
        return enum_('Sex', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_AbilityBonusActivator(self, o, b):
        _loc3_ = None
        return enum_('AbilityBonusActivator', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_AbilityBonusCatalyst(self, o, b):
        _loc3_ = None
        return enum_('AbilityBonusCatalyst', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_BonusItemKind(self, o, b):
        _loc3_ = None
        return enum_('BonusItemKind', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_DamageType(self, o, b):
        _loc3_ = None
        return enum_('DamageType', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_ProcExecutionType(self, o, b):
        _loc3_ = None
        return enum_('ProcExecutionType', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_ProcStat(self, o, b):
        _loc3_ = None
        return enum_('ProcStat', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_StatClass(self, o, b):
        _loc3_ = None
        return enum_('StatClass', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_StatFirstName(self, o, b):
        _loc3_ = None
        return enum_('StatFirstName', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_StatOperator(self, o, b):
        _loc3_ = None
        return enum_('StatOperator', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_StatSubName(self, o, b):
        _loc3_ = None
        return enum_('StatSubName', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_StatTag(self, o, b):
        _loc3_ = None
        return enum_('StatTag', b.readInt())

    def read_ru_bdirect_overkings_dto_stats_StatType(self, o, b):
        _loc3_ = None
        return enum_('StatType', b.readInt())

    def read_ru_bdirect_overkings_dto_system_EnterServiceResult(self, o, b):
        _loc3_ = None
        return enum_('EnterServiceResult', b.readInt())

    def read_ru_bdirect_overkings_dto_text_TemplateTextValueType(self, o, b):
        _loc3_ = None
        return enum_('TemplateTextValueType', b.readInt())

    def read_ru_bdirect_overkings_dto_tournament_League(self, o, b):
        _loc3_ = None
        return enum_('League', b.readByte())

    def read_ru_bdirect_overkings_dto_tournament_TournamentStanding(self, o, b):
        _loc3_ = None
        return enum_('TournamentStanding', b.readByte())

    def read_ru_bdirect_overkings_dto_tournament_TournamentTeamType(self, o, b):
        _loc3_ = None
        return enum_('TournamentTeamType', b.readByte())

    def read_ru_bdirect_overkings_dto_trade_TradeCancelType(self, o, b):
        _loc3_ = None
        return enum_('TradeCancelType', b.readInt())

    def read_ru_bdirect_overkings_dto_trade_TradeCommitResult(self, o, b):
        _loc3_ = None
        return enum_('TradeCommitResult', b.readInt())

    def read_ru_bdirect_overkings_dto_trade_TradePrepareResult(self, o, b):
        _loc3_ = None
        return enum_('TradePrepareResult', b.readInt())

    def write_lmbrd_commands_CommandFailedReply(self, o, b):
        if o.get('exceptionClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CommandFailedReply#exceptionClass")')
        b.writeString(o.get('exceptionClass'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if not o.get('stackTrace'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('stackTrace'))

    def write_lmbrd_commands_ServiceCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_lmbrd_commands_ServiceReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_lmbrd_core_ServiceId(self, o, b):
        if isnan_(o.get('id')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('id'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceId#type")')
        b.writeInt(eid(o.get('type')))

    def write_lmbrd_zn_cluster_dto_SequencedPacketImpl(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_lmbrd_zn_serial_UUID(self, o, b):
        b.writeLong(o.get('clockSeqAndNode'))
        b.writeLong(o.get('time'))

    def write_ru_bdirect_overkings_cmd_CommandExecutedReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_CommandExecutedTimedReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('replyTimestamp'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_CommandSuccessReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeByte((1 if o.get('success') else 0))

    def write_ru_bdirect_overkings_cmd_CommandSuccessTimedReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('replyTimestamp'))
        b.writeInt(o.get('seqId'))
        b.writeByte((1 if o.get('success') else 0))

    def write_ru_bdirect_overkings_cmd_account_AbstractLoginCommand(self, o, b):
        if o.get('locale') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractLoginCommand#locale")')
        b.writeString(o.get('locale'))
        b.writeInt(o.get('seqId'))
        b.writeLong(o.get('serialsVersion'))
        b.writeInt(o.get('timeZoneOffset'))

    def write_ru_bdirect_overkings_cmd_account_ApplySecurityCodeCommand(self, o, b):
        if o.get('authToken') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ApplySecurityCodeCommand#authToken")')
        self.write_ru_bdirect_overkings_dto_site_AuthToken(o.get('authToken'),b)
        if o.get('code') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ApplySecurityCodeCommand#code")')
        b.writeString(o.get('code'))
        if o.get('k1') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ApplySecurityCodeCommand#k1")')
        b.writeString(o.get('k1'))
        if o.get('k2') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ApplySecurityCodeCommand#k2")')
        b.writeString(o.get('k2'))
        if o.get('login') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ApplySecurityCodeCommand#login")')
        b.writeString(o.get('login'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_account_ApplySecurityCodeReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ApplySecurityCodeReply#result")')
        b.writeInt(eid(o.get('result')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_account_ExternalFriendOnlineNotify(self, o, b):
        if o.get('externalId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExternalFriendOnlineNotify#externalId")')
        b.writeString(o.get('externalId'))
        b.writeByte((1 if o.get('online') else 0))

    def write_ru_bdirect_overkings_cmd_account_ExternalFriendsStateNotify(self, o, b):
        if o.get('onlineExternalIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExternalFriendsStateNotify#onlineExternalIds")')
        b.writeInt(len(o.get('onlineExternalIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('onlineExternalIds') or []):
            b.writeString(o.get('onlineExternalIds')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_account_GetNewAuthTokenCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_account_GetNewAuthTokenReply(self, o, b):
        if o.get('authToken') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetNewAuthTokenReply#authToken")')
        self.write_ru_bdirect_overkings_dto_site_AuthToken(o.get('authToken'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_account_GetRegisteredCharactersCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_account_LoginAccountInfo(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('accountId')):
            raise ValueError('new SerialException("Non-null constraint violation: LoginAccountInfo#accountId")')
        b.writeLong(o.get('accountId'))
        if o.get('characters') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginAccountInfo#characters")')
        b.writeInt(len(o.get('characters') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('characters') or []):
            self.write_ru_bdirect_overkings_dto_chars_CharacterInfo(o.get('characters')[_loc3_],b)
            _loc3_ += 1
        if o.get('clusterId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginAccountInfo#clusterId")')
        b.writeByte(eid(o.get('clusterId')))
        if o.get('configs') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginAccountInfo#configs")')
        b.writeInt(len(o.get('configs') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('configs') or []):
            self.write_ru_bdirect_overkings_dto_system_ClientConfig(o.get('configs')[_loc3_],b)
            _loc3_ += 1
        b.writeByte((1 if o.get('dealershipEnabled') else 0))
        b.writeInt(o.get('onlineCount'))
        if o.get('permissions') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginAccountInfo#permissions")')
        b.writeInt(len(o.get('permissions') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('permissions') or []):
            b.writeInt(eid(o.get('permissions')[_loc3_]))
            _loc3_ += 1
        b.writeLong(o.get('serialsVersion'))
        b.writeLong(o.get('serverTime'))
        if o.get('smsId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginAccountInfo#smsId")')
        b.writeString(o.get('smsId'))

    def write_ru_bdirect_overkings_cmd_account_LoginCommand(self, o, b):
        _loc3_ = 0
        if not o.get('authToken'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_site_AuthToken(o.get('authToken'),b)
        if not o.get('externalFriendIds'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('externalFriendIds') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('externalFriendIds') or []):
                b.writeString(o.get('externalFriendIds')[_loc3_])
                _loc3_ += 1
        if o.get('k1') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginCommand#k1")')
        b.writeString(o.get('k1'))
        if o.get('k2') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginCommand#k2")')
        b.writeString(o.get('k2'))
        if o.get('locale') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginCommand#locale")')
        b.writeString(o.get('locale'))
        if o.get('login') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginCommand#login")')
        b.writeString(o.get('login'))
        b.writeInt(o.get('seqId'))
        b.writeLong(o.get('serialsVersion'))
        b.writeInt(o.get('timeZoneOffset'))

    def write_ru_bdirect_overkings_cmd_account_LoginReply(self, o, b):
        if not o.get('loginInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_cmd_account_LoginAccountInfo(o.get('loginInfo'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('status') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoginReply#status")')
        b.writeInt(eid(o.get('status')))

    def write_ru_bdirect_overkings_cmd_account_SetConnectionInfo(self, o, b):
        b.writeInt(o.get('connectionType'))
        if o.get('ip') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SetConnectionInfo#ip")')
        b.writeString(o.get('ip'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_admin_ChangeSocialEnabledCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: ChangeSocialEnabledCommand#charId")')
        b.writeLong(o.get('charId'))
        b.writeByte((1 if o.get('enable') else 0))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_admin_CleanupSocialCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: CleanupSocialCommand#charId")')
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_admin_ReportCharacterCommand(self, o, b):
        if o.get('channelLocator') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ReportCharacterCommand#channelLocator")')
        self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('channelLocator'),b)
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ReportCharacterCommand#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)
        if not o.get('dampAction'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_admin_DampAction(o.get('dampAction'),b)
        if isnan_(o.get('mailMessageId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('mailMessageId'))
        b.writeByte((1 if o.get('negative') else 0))
        if o.get('reason') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ReportCharacterCommand#reason")')
        b.writeString(o.get('reason'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_admin_UndampCharacterCommand(self, o, b):
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UndampCharacterCommand#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_EnterRegionNotify(self, o, b):
        b.writeInt(o.get('currentMapNode'))
        b.writeByte((1 if o.get('dangerousRegion') else 0))
        if not o.get('map'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_advmap_AdvMap(o.get('map'),b)
        b.writeByte((1 if o.get('pillageRegion') else 0))
        if o.get('regionName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterRegionNotify#regionName")')
        b.writeString(o.get('regionName'))

    def write_ru_bdirect_overkings_cmd_advmap_EnterWorldCommand(self, o, b):
        b.writeByte((1 if o.get('asCommonPlayer') else 0))
        if isnan_(o.get('characterId')):
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldCommand#characterId")')
        b.writeLong(o.get('characterId'))
        if o.get('clientType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldCommand#clientType")')
        b.writeInt(eid(o.get('clientType')))
        b.writeInt(o.get('clientVersion'))
        b.writeByte((1 if o.get('debugPlayer') else 0))
        if o.get('k1') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldCommand#k1")')
        b.writeString(o.get('k1'))
        if o.get('k2') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldCommand#k2")')
        b.writeString(o.get('k2'))
        b.writeInt(o.get('seqId'))
        if not o.get('trialParams'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_cmd_advmap_EnterWorldCommandTrialParams(o.get('trialParams'),b)

    def write_ru_bdirect_overkings_cmd_advmap_EnterWorldCommandTrialParams(self, o, b):
        b.writeInt(o.get('trialServiceId'))
        if o.get('userId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldCommandTrialParams#userId")')
        b.writeString(o.get('userId'))

    def write_ru_bdirect_overkings_cmd_advmap_EnterWorldReply(self, o, b):
        _loc3_ = 0
        if o.get('activeCooldowns') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#activeCooldowns")')
        b.writeInt(len(o.get('activeCooldowns') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('activeCooldowns') or []):
            self.write_ru_bdirect_overkings_cmd_itemizer_CooldownInfo(o.get('activeCooldowns')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('activeFriendsCount')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('activeFriendsCount'))
        if o.get('activeQuests') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#activeQuests")')
        self.write_ru_bdirect_overkings_cmd_quests_QuestsListReply(o.get('activeQuests'),b)
        if not o.get('activeServiceInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_services_ServiceInfo(o.get('activeServiceInfo'),b)
        if o.get('authToken') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#authToken")')
        b.writeString(o.get('authToken'))
        if o.get('autoConsumePrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#autoConsumePrototypeIds")')
        b.writeInt(len(o.get('autoConsumePrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('autoConsumePrototypeIds') or []):
            b.writeLong(o.get('autoConsumePrototypeIds')[_loc3_])
            _loc3_ += 1
        if o.get('awardedClans') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#awardedClans")')
        b.writeInt(len(o.get('awardedClans') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('awardedClans') or []):
            self.write_ru_bdirect_overkings_dto_clans_ClanAwardOwner(o.get('awardedClans')[_loc3_],b)
            _loc3_ += 1
        if not o.get('backgroundProfileGift'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_chars_BackgroundProfileGiftDto(o.get('backgroundProfileGift'),b)
        if o.get('balance') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#balance")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterBalance(o.get('balance'),b)
        b.writeByte((1 if o.get('bottlesAutoUse') else 0))
        if o.get('characterStatMultipliers') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#characterStatMultipliers")')
        b.writeInt(len(o.get('characterStatMultipliers') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('characterStatMultipliers') or []):
            self.write_ru_bdirect_overkings_dto_chars_CharacterStatMultiplier(o.get('characterStatMultipliers')[_loc3_],b)
            _loc3_ += 1
        if o.get('charactersAwaitingDeletion') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#charactersAwaitingDeletion")')
        b.writeInt(len(o.get('charactersAwaitingDeletion') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('charactersAwaitingDeletion') or []):
            self.write_ru_bdirect_overkings_dto_chars_CharacterAwaitingDeletion(o.get('charactersAwaitingDeletion')[_loc3_],b)
            _loc3_ += 1
        if not o.get('clanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanMemberInfo(o.get('clanInfo'),b)
        if not o.get('clanRelations'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_relations_ClanRelations(o.get('clanRelations'),b)
        if o.get('configs') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#configs")')
        b.writeInt(len(o.get('configs') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('configs') or []):
            self.write_ru_bdirect_overkings_dto_system_ClientConfig(o.get('configs')[_loc3_],b)
            _loc3_ += 1
        b.writeLong(o.get('currentTime'))
        b.writeLong(o.get('dailyLoginBonusNextGiftDelay'))
        b.writeByte((1 if o.get('experienceGrowthDisabled') else 0))
        if o.get('gameConfig') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#gameConfig")')
        self.write_ru_bdirect_overkings_dto_system_ClientGameConfig(o.get('gameConfig'),b)
        if not o.get('group'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_chars_GroupInfo(o.get('group'),b)
        b.writeByte((1 if o.get('hasUnreadMessages') else 0))
        b.writeByte((1 if o.get('hasUnseenGifts') else 0))
        if o.get('interactionRestrictions') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#interactionRestrictions")')
        b.writeInt(len(o.get('interactionRestrictions') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('interactionRestrictions') or []):
            self.write_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionDto(o.get('interactionRestrictions')[_loc3_],b)
            _loc3_ += 1
        if o.get('inventoryState') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#inventoryState")')
        self.write_ru_bdirect_overkings_dto_items_InventoryState(o.get('inventoryState'),b)
        if not o.get('juniorCharacter'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterConfigDto(o.get('juniorCharacter'),b)
        b.writeInt(o.get('maxCraftPoints'))
        b.writeInt(o.get('maxProfessionSkillPerLevel'))
        b.writeLong(o.get('premiumAccountTimeLeft'))
        if o.get('professionSkills') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#professionSkills")')
        b.writeInt(len(o.get('professionSkills') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('professionSkills') or []):
            b.writeInt(o.get('professionSkills')[_loc3_])
            _loc3_ += 1
        if o.get('quickPanelConfig') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#quickPanelConfig")')
        self.write_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig(o.get('quickPanelConfig'),b)
        if o.get('relatedCharacters') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterWorldReply#relatedCharacters")')
        b.writeInt(len(o.get('relatedCharacters') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('relatedCharacters') or []):
            self.write_ru_bdirect_overkings_dto_relations_RelatedCharacter(o.get('relatedCharacters')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('timeTillDealerExpiration')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('timeTillDealerExpiration'))
        b.writeByte((1 if o.get('useAchieves') else 0))

    def write_ru_bdirect_overkings_cmd_advmap_GetNPCStatusesCommand(self, o, b):
        b.writeInt(o.get('locationId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_GetNPCStatusesReply(self, o, b):
        _loc3_ = 0
        if o.get('npcStatuses') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetNPCStatusesReply#npcStatuses")')
        b.writeInt(len(o.get('npcStatuses') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('npcStatuses') or []):
            b.writeInt(eid(o.get('npcStatuses')[_loc3_]))
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('servicePoints') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetNPCStatusesReply#servicePoints")')
        b.writeInt(len(o.get('servicePoints') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePoints') or []):
            b.writeString(o.get('servicePoints')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_advmap_GetPortalInfoCommand(self, o, b):
        b.writeInt(o.get('nodeId'))
        if o.get('portalServiceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPortalInfoCommand#portalServiceId")')
        self.write_lmbrd_core_ServiceId(o.get('portalServiceId'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_GetPortalInfoReply(self, o, b):
        b.writeByte((1 if o.get('dangerous') else 0))
        b.writeInt(o.get('maxLevel'))
        b.writeInt(o.get('minLevel'))
        b.writeByte((1 if o.get('pillage') else 0))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_GetServiceInfo(self, o, b):
        if o.get('activeQuests') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetServiceInfo#activeQuests")')
        b.writeInt(len(o.get('activeQuests') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('activeQuests') or []):
            b.writeLong(o.get('activeQuests')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))
        if o.get('servicePoint') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetServiceInfo#servicePoint")')
        self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePoint'),b)

    def write_ru_bdirect_overkings_cmd_advmap_GetServiceInfoReply(self, o, b):
        if not o.get('castleState'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_advmap_CastleStateDto(o.get('castleState'),b)
        b.writeByte((1 if o.get('enabled') else 0))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('services') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetServiceInfoReply#services")')
        b.writeInt(len(o.get('services') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('services') or []):
            self.write_ru_bdirect_overkings_dto_ServiceBanner(o.get('services')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_advmap_GetTeleportableServicesCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_GetTeleportableServicesReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('servicePoints') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetTeleportableServicesReply#servicePoints")')
        b.writeInt(len(o.get('servicePoints') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePoints') or []):
            self.write_ru_bdirect_overkings_dto_advmap_AdvMapServicePointInfo(o.get('servicePoints')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_advmap_GetTurnPointsConsumptionCommand(self, o, b):
        b.writeDouble(o.get('pathLength'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_GetTurnPointsConsumptionReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('turnPoints'))

    def write_ru_bdirect_overkings_cmd_advmap_LocationLevelInvalidNotify(self, o, b):
        b.writeInt(o.get('locatoinId'))
        b.writeInt(o.get('maxLevel'))
        b.writeInt(o.get('minLevel'))

    def write_ru_bdirect_overkings_cmd_advmap_MapLoadedCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_MovementCommand(self, o, b):
        if o.get('path') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MovementCommand#path")')
        b.writeInt(len(o.get('path') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('path') or []):
            b.writeInt(o.get('path')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_MovementReply(self, o, b):
        b.writeLong(o.get('movementTime'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_SetCurrentNodeNotify(self, o, b):
        b.writeInt(o.get('currentMapNode'))

    def write_ru_bdirect_overkings_cmd_advmap_StopMovementCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_advmap_UpdateTurnPointsNotify(self, o, b):
        b.writeDouble(o.get('maxTurnPoints'))
        b.writeDouble(o.get('turnPoints'))

    def write_ru_bdirect_overkings_cmd_auction_AuctionSearchCommand(self, o, b):
        b.writeInt(o.get('pageId'))
        if o.get('query') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuctionSearchCommand#query")')
        self.write_ru_bdirect_overkings_dto_auction_AuctionQuery(o.get('query'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_auction_AuctionSearchReply(self, o, b):
        if o.get('lots') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuctionSearchReply#lots")')
        b.writeInt(len(o.get('lots') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('lots') or []):
            self.write_ru_bdirect_overkings_dto_auction_AuctionLot(o.get('lots')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('replyTimestamp'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_cmd_auction_CreateBidCommand(self, o, b):
        b.writeLong(o.get('itemId'))
        if isnan_(o.get('pageId')):
            raise ValueError('new SerialException("Non-null constraint violation: CreateBidCommand#pageId")')
        b.writeInt(o.get('pageId'))
        if o.get('query') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CreateBidCommand#query")')
        self.write_ru_bdirect_overkings_dto_auction_AuctionQuery(o.get('query'),b)
        b.writeInt(o.get('seqId'))
        b.writeLong(o.get('value'))

    def write_ru_bdirect_overkings_cmd_auction_CreateLotCommand(self, o, b):
        if isnan_(o.get('buyOutPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('buyOutPrice'))
        b.writeLong(o.get('itemId'))
        if o.get('query') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CreateLotCommand#query")')
        self.write_ru_bdirect_overkings_dto_auction_AuctionQuery(o.get('query'),b)
        b.writeInt(o.get('seqId'))
        b.writeLong(o.get('startPrice'))
        if o.get('time') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CreateLotCommand#time")')
        b.writeInt(eid(o.get('time')))

    def write_ru_bdirect_overkings_cmd_auction_GetCreateLotPriceCommand(self, o, b):
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_auction_GetCreateLotPriceReply(self, o, b):
        if o.get('prices') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetCreateLotPriceReply#prices")')
        b.writeInt(len(o.get('prices') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('prices') or []):
            b.writeLong(o.get('prices')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_auction_LotCanceledNotify(self, o, b):
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LotCanceledNotify#item")')
        self.write_ru_bdirect_overkings_dto_items_ItemInstance(o.get('item'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_auction_LotExpiredNotify(self, o, b):
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LotExpiredNotify#item")')
        self.write_ru_bdirect_overkings_dto_items_ItemInstance(o.get('item'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_auction_LotOperationCommand(self, o, b):
        b.writeLong(o.get('itemId'))
        if o.get('query') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LotOperationCommand#query")')
        self.write_ru_bdirect_overkings_dto_auction_AuctionQuery(o.get('query'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_auction_LotOperationReply(self, o, b):
        if o.get('lots') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LotOperationReply#lots")')
        b.writeInt(len(o.get('lots') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('lots') or []):
            self.write_ru_bdirect_overkings_dto_auction_AuctionLot(o.get('lots')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('replyTimestamp'))
        b.writeByte((1 if o.get('result') else 0))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_cmd_auction_LotSoldNotify(self, o, b):
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LotSoldNotify#item")')
        self.write_ru_bdirect_overkings_dto_items_ItemInstance(o.get('item'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_auction_LotWonNotify(self, o, b):
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LotWonNotify#item")')
        self.write_ru_bdirect_overkings_dto_items_ItemInstance(o.get('item'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_auction_OutbiddedNotify(self, o, b):
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OutbiddedNotify#item")')
        self.write_ru_bdirect_overkings_dto_items_ItemInstance(o.get('item'),b)
        if isnan_(o.get('minNextBid')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('minNextBid'))
        b.writeLong(o.get('newBid'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_auction_RemoveLotCommand(self, o, b):
        b.writeLong(o.get('itemId'))
        if o.get('query') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RemoveLotCommand#query")')
        self.write_ru_bdirect_overkings_dto_auction_AuctionQuery(o.get('query'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_bank_BuyBankSlotCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_bank_BuyBankSlotReply(self, o, b):
        if isnan_(o.get('nextSlotPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('nextSlotPrice'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_bank_MoveSharedBankItemCommand(self, o, b):
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveSharedBankItemCommand#bagId")')
        b.writeLong(o.get('bagId'))
        b.writeByte(o.get('bagOrder'))
        b.writeInt(o.get('count'))
        b.writeByte((1 if o.get('findBestSlot') else 0))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveSharedBankItemCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        b.writeByte(o.get('type'))

    def write_ru_bdirect_overkings_cmd_bank_castle_BuyCastleBankSlotCommand(self, o, b):
        b.writeLong(o.get('expectedPrice'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_bank_castle_CastleBankChangedNotify(self, o, b):
        if o.get('diff') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleBankChangedNotify#diff")')
        self.write_ru_bdirect_overkings_dto_bank_SharedBankDiff(o.get('diff'),b)

    def write_ru_bdirect_overkings_cmd_bank_castle_GetCastleBankStateCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_bank_castle_GetCastleBankStateReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if not o.get('state'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_bank_BankState(o.get('state'),b)

    def write_ru_bdirect_overkings_cmd_bank_castle_MoveCastleBankItemCommand(self, o, b):
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveCastleBankItemCommand#bagId")')
        b.writeLong(o.get('bagId'))
        b.writeByte(o.get('bagOrder'))
        b.writeInt(o.get('count'))
        b.writeByte((1 if o.get('findBestSlot') else 0))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveCastleBankItemCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        b.writeByte(o.get('type'))

    def write_ru_bdirect_overkings_cmd_bank_castle_TransferMoneyToCastleBankCommand(self, o, b):
        b.writeLong(o.get('amount'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_bank_clan_ClanBankChangedNotify(self, o, b):
        if o.get('diff') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanBankChangedNotify#diff")')
        self.write_ru_bdirect_overkings_dto_bank_SharedBankDiff(o.get('diff'),b)

    def write_ru_bdirect_overkings_cmd_bank_clan_GetClanBankStateCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_bank_clan_GetClanBankStateReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if not o.get('state'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_bank_BankState(o.get('state'),b)

    def write_ru_bdirect_overkings_cmd_bank_clan_MoveClanBankItemCommand(self, o, b):
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveClanBankItemCommand#bagId")')
        b.writeLong(o.get('bagId'))
        b.writeByte(o.get('bagOrder'))
        b.writeInt(o.get('count'))
        b.writeByte((1 if o.get('findBestSlot') else 0))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveClanBankItemCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        b.writeByte(o.get('type'))

    def write_ru_bdirect_overkings_cmd_bank_clan_TransferMoneyToClanBankCommand(self, o, b):
        b.writeLong(o.get('amount'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_AbilityTerminateNotify(self, o, b):
        if o.get('abilityStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbilityTerminateNotify#abilityStatName")')
        b.writeInt(eid(o.get('abilityStatName')))
        if o.get('effectName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbilityTerminateNotify#effectName")')
        b.writeInt(eid(o.get('effectName')))
        b.writeLong(o.get('timeLeft'))

    def write_ru_bdirect_overkings_cmd_battlefield_AttackAllyCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('targetId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAbilityTear(self, o, b):
        if o.get('abilities') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldAbilityTear#abilities")')
        b.writeInt(len(o.get('abilities') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('abilities') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldAbilityInfo(o.get('abilities')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('unitId')):
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldAbilityTear#unitId")')
        b.writeLong(o.get('unitId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAbilityUpdate(self, o, b):
        b.writeInt(o.get('condition'))
        b.writeInt(o.get('type'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirCreateNotify(self, o, b):
        if o.get('abilityType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldAirCreateNotify#abilityType")')
        b.writeInt(eid(o.get('abilityType')))
        if o.get('airObject') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldAirCreateNotify#airObject")')
        self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldAirObject(o.get('airObject'),b)
        b.writeLong(o.get('t'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirDeleteNotify(self, o, b):
        b.writeInt(o.get('deathX'))
        b.writeInt(o.get('deathY'))
        b.writeInt(o.get('id'))
        b.writeLong(o.get('t'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldAirUpdateNotify(self, o, b):
        if o.get('airObject') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldAirUpdateNotify#airObject")')
        self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldAirObject(o.get('airObject'),b)
        b.writeLong(o.get('t'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldBagCommand(self, o, b):
        if o.get('bags') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldBagCommand#bags")')
        b.writeInt(len(o.get('bags') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('bags') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldBag(o.get('bags')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('command'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldBossDropLockedNotify(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldCloseNotify(self, o, b):
        b.writeLong(o.get('closeDelay'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldConsumeNotify(self, o, b):
        b.writeInt(o.get('count'))
        b.writeLong(o.get('itemId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldDeathNotify(self, o, b):
        if isnan_(o.get('instantRespawnPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('instantRespawnPrice'))
        b.writeByte((1 if o.get('manualRespawn') else 0))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if isnan_(o.get('respawnDelay')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('respawnDelay'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldDraw(self, o, b):
        b.writeByte((1 if o.get('draw') else 0))
        if o.get('lines') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldDraw#lines")')
        b.writeInt(len(o.get('lines') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('lines') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_FlashLine(o.get('lines')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldExitSpectatorCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetBuffsCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetBuffsReply(self, o, b):
        _loc3_ = 0
        if not o.get('bonusInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('bonusInfo') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('bonusInfo') or []):
                self.write_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo(o.get('bonusInfo')[_loc3_],b)
                _loc3_ += 1
        if not o.get('buffInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('buffInfo') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('buffInfo') or []):
                self.write_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo(o.get('buffInfo')[_loc3_],b)
                _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldGetCharStateReply(self, o, b):
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldGroundObjectNotify(self, o, b):
        b.writeByte((1 if o.get('create') else 0))
        b.writeInt(o.get('duration'))
        if o.get('object') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldGroundObjectNotify#object")')
        self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObject(o.get('object'),b)

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinCompleteCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinNotify(self, o, b):
        b.writeByte((1 if o.get('focused') else 0))
        b.writeInt(o.get('joinType'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('sourceId'))
        if o.get('unit') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinNotify#unit")')
        self.write_ru_bdirect_overkings_dto_battlefield_BFUnit(o.get('unit'),b)
        b.writeByte((1 if o.get('warstate') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldJoinReply(self, o, b):
        _loc3_ = 0
        if o.get('bags') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#bags")')
        b.writeInt(len(o.get('bags') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('bags') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldBag(o.get('bags')[_loc3_],b)
            _loc3_ += 1
        if o.get('battlefieldPlayers') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#battlefieldPlayers")')
        b.writeInt(len(o.get('battlefieldPlayers') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('battlefieldPlayers') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_BriefPlayerInfo(o.get('battlefieldPlayers')[_loc3_],b)
            _loc3_ += 1
        if o.get('bindService') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#bindService")')
        self.write_lmbrd_core_ServiceId(o.get('bindService'),b)
        if o.get('characters') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#characters")')
        b.writeInt(len(o.get('characters') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('characters') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_CharacterWithAbilities(o.get('characters')[_loc3_],b)
            _loc3_ += 1
        if o.get('corpses') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#corpses")')
        b.writeInt(len(o.get('corpses') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('corpses') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse(o.get('corpses')[_loc3_],b)
            _loc3_ += 1
        if o.get('difficultyLevel') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#difficultyLevel")')
        b.writeInt(eid(o.get('difficultyLevel')))
        b.writeByte((1 if o.get('directVisibilitySortOrder') else 0))
        if o.get('focusState') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#focusState")')
        self.write_ru_bdirect_overkings_dto_battlefield_FocusState(o.get('focusState'),b)
        if o.get('groundObjects') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#groundObjects")')
        b.writeInt(len(o.get('groundObjects') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('groundObjects') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObject(o.get('groundObjects')[_loc3_],b)
            _loc3_ += 1
        if o.get('iam') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#iam")')
        self.write_ru_bdirect_overkings_dto_battlefield_BFUnit(o.get('iam'),b)
        b.writeLong(o.get('instanceId'))
        if o.get('kind') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#kind")')
        b.writeInt(eid(o.get('kind')))
        if not o.get('myCorpse'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse(o.get('myCorpse'),b)
        if o.get('obstacles') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldJoinReply#obstacles")')
        b.writeInt(len(o.get('obstacles') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('obstacles') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_Obstacle(o.get('obstacles')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeByte((1 if o.get('spectator') else 0))
        b.writeByte((1 if o.get('useJuniorConfig') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldLeaveNotify(self, o, b):
        b.writeByte((1 if o.get('fade') else 0))
        if not o.get('killAbilityName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('killAbilityName')))
        b.writeInt(o.get('leaveType'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('unitId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldLeaveReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerEnteredNotify(self, o, b):
        if o.get('character') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldPlayerEnteredNotify#character")')
        self.write_ru_bdirect_overkings_dto_battlefield_CharacterWithAbilities(o.get('character'),b)

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerLeaveNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldPlayerLeaveNotify#charId")')
        b.writeLong(o.get('charId'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldPlayerUpdateNotify(self, o, b):
        if o.get('playerInfo') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldPlayerUpdateNotify#playerInfo")')
        self.write_ru_bdirect_overkings_dto_battlefield_BriefPlayerInfo(o.get('playerInfo'),b)

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldRespawnNotify(self, o, b):
        if o.get('iam') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldRespawnNotify#iam")')
        self.write_ru_bdirect_overkings_dto_battlefield_BFUnit(o.get('iam'),b)
        b.writeByte((1 if o.get('wasKilled') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldStatusPointsLockedNotify(self, o, b):
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeByte((1 if o.get('tooEasyWin') else 0))
        b.writeByte((1 if o.get('tooLargeLevelDifference') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldTouchCommand(self, o, b):
        b.writeInt(o.get('id'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('type'))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldUpdateCorpse(self, o, b):
        b.writeInt(o.get('action'))
        if o.get('corpse') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldUpdateCorpse#corpse")')
        self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse(o.get('corpse'),b)
        if not o.get('explodeAbilityName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('explodeAbilityName')))

    def write_ru_bdirect_overkings_cmd_battlefield_BattlefieldWarStateNotify(self, o, b):
        b.writeByte((1 if o.get('pvpOn') else 0))
        b.writeByte((1 if o.get('warState') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_BossHitbarStateNotify(self, o, b):
        b.writeInt(o.get('currentPoints'))
        b.writeInt(o.get('maxPoints'))
        b.writeByte((1 if o.get('show') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_BossPhaseNotify(self, o, b):
        if o.get('kind') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BossPhaseNotify#kind")')
        b.writeInt(eid(o.get('kind')))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeByte((1 if o.get('on') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_BoundedMicrogameNotify(self, o, b):
        b.writeInt(o.get('maxValue'))
        if o.get('microgameStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BoundedMicrogameNotify#microgameStatName")')
        b.writeInt(eid(o.get('microgameStatName')))
        b.writeInt(o.get('value'))

    def write_ru_bdirect_overkings_cmd_battlefield_ChangeCooldownTimeNotify(self, o, b):
        b.writeLong(o.get('multiplier'))

    def write_ru_bdirect_overkings_cmd_battlefield_ChangeFocusCommand(self, o, b):
        if o.get('focus') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChangeFocusCommand#focus")')
        b.writeInt(eid(o.get('focus')))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetId')):
            raise ValueError('new SerialException("Non-null constraint violation: ChangeFocusCommand#targetId")')
        b.writeLong(o.get('targetId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ChangeRelationNotify(self, o, b):
        if o.get('relation') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChangeRelationNotify#relation")')
        b.writeInt(eid(o.get('relation')))
        if isnan_(o.get('targetId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('targetId'))

    def write_ru_bdirect_overkings_cmd_battlefield_DifficultyAccessNotify(self, o, b):
        if o.get('difficultyLevel') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DifficultyAccessNotify#difficultyLevel")')
        b.writeInt(eid(o.get('difficultyLevel')))

    def write_ru_bdirect_overkings_cmd_battlefield_DifficultyActivatedNotify(self, o, b):
        if o.get('difficultyLevel') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DifficultyActivatedNotify#difficultyLevel")')
        b.writeInt(eid(o.get('difficultyLevel')))
        if o.get('serviceName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DifficultyActivatedNotify#serviceName")')
        b.writeString(o.get('serviceName'))

    def write_ru_bdirect_overkings_cmd_battlefield_DropProbabilityChangedNotify(self, o, b):
        if o.get('playerName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DropProbabilityChangedNotify#playerName")')
        b.writeString(o.get('playerName'))
        b.writeByte((1 if o.get('totallyAbsent') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_DropReducedNotify(self, o, b):
        b.writeInt(o.get('cause'))

    def write_ru_bdirect_overkings_cmd_battlefield_DuelScoreNotify(self, o, b):
        b.writeInt(o.get('enemyScore'))
        b.writeInt(o.get('yourScore'))

    def write_ru_bdirect_overkings_cmd_battlefield_DuelTerminateNotify(self, o, b):
        b.writeLong(o.get('timeLeft'))

    def write_ru_bdirect_overkings_cmd_battlefield_DuelTimeNotify(self, o, b):
        b.writeInt(o.get('actionType'))
        b.writeLong(o.get('time'))

    def write_ru_bdirect_overkings_cmd_battlefield_DuelWinNotify(self, o, b):
        b.writeByte((1 if o.get('group') else 0))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DuelWinNotify#result")')
        b.writeInt(eid(o.get('result')))
        b.writeByte((1 if o.get('technical') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_ExpGrowthStoppedNotify(self, o, b):
        if not o.get('playerName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('playerName'))

    def write_ru_bdirect_overkings_cmd_battlefield_FocusStateNotify(self, o, b):
        if o.get('state') == None:
            raise ValueError('new SerialException("Non-null constraint violation: FocusStateNotify#state")')
        self.write_ru_bdirect_overkings_dto_battlefield_FocusState(o.get('state'),b)

    def write_ru_bdirect_overkings_cmd_battlefield_HateClassNotify(self, o, b):
        if o.get('charClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: HateClassNotify#charClass")')
        b.writeInt(eid(o.get('charClass')))
        if o.get('kind') == None:
            raise ValueError('new SerialException("Non-null constraint violation: HateClassNotify#kind")')
        b.writeInt(eid(o.get('kind')))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeByte((1 if o.get('on') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_HitPointsNotify(self, o, b):
        if not o.get('abilityStatName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('abilityStatName')))
        b.writeInt(o.get('currentPoints'))
        b.writeInt(o.get('maxPoints'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('sourceId'))

    def write_ru_bdirect_overkings_cmd_battlefield_InstantRespawnCommand(self, o, b):
        if o.get('battlefieldKind') == None:
            raise ValueError('new SerialException("Non-null constraint violation: InstantRespawnCommand#battlefieldKind")')
        b.writeInt(eid(o.get('battlefieldKind')))
        b.writeLong(o.get('money'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_InvalidPairedSurviveGroupNotify(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_battlefield_LootAllyCommand(self, o, b):
        b.writeInt(o.get('corpseId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_LootingBetRequest(self, o, b):
        if isnan_(o.get('index')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('index'))
        if o.get('requestedBet') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LootingBetRequest#requestedBet")')
        b.writeInt(eid(o.get('requestedBet')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_LootingBetResult(self, o, b):
        if o.get('bet') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LootingBetResult#bet")')
        b.writeInt(eid(o.get('bet')))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LootingBetResult#name")')
        b.writeString(o.get('name'))
        b.writeInt(o.get('roll'))

    def write_ru_bdirect_overkings_cmd_battlefield_LootingFinishedCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_LootingResultNotify(self, o, b):
        if o.get('bets') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LootingResultNotify#bets")')
        b.writeInt(len(o.get('bets') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('bets') or []):
            self.write_ru_bdirect_overkings_cmd_battlefield_LootingBetResult(o.get('bets')[_loc3_],b)
            _loc3_ += 1
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LootingResultNotify#item")')
        self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('item'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if isnan_(o.get('winnerId')):
            raise ValueError('new SerialException("Non-null constraint violation: LootingResultNotify#winnerId")')
        b.writeLong(o.get('winnerId'))
        if o.get('winnerName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LootingResultNotify#winnerName")')
        b.writeString(o.get('winnerName'))

    def write_ru_bdirect_overkings_cmd_battlefield_LootingStateNotify(self, o, b):
        b.writeInt(o.get('command'))
        b.writeLong(o.get('corpseId'))
        if not o.get('states'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.writeMap(o.get('states'),b)
        b.writeLong(o.get('timeElapsed'))

    def write_ru_bdirect_overkings_cmd_battlefield_MageMicrogameNotify(self, o, b):
        b.writeInt(o.get('earthEnergy'))
        b.writeInt(o.get('maxValue'))
        if o.get('microgameStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MageMicrogameNotify#microgameStatName")')
        b.writeInt(eid(o.get('microgameStatName')))
        b.writeInt(o.get('skyEnergy'))

    def write_ru_bdirect_overkings_cmd_battlefield_MoveAllyCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_cmd_battlefield_MoveCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_cmd_battlefield_PlayerEnteredNotify(self, o, b):
        _loc3_ = 0
        if not o.get('allies'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('allies') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('allies') or []):
                b.writeString(o.get('allies')[_loc3_])
                _loc3_ += 1
        if not o.get('enemies'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('enemies') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('enemies') or []):
                b.writeString(o.get('enemies')[_loc3_])
                _loc3_ += 1
        b.writeByte((1 if o.get('enemy') else 0))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if not o.get('playerName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('playerName'))

    def write_ru_bdirect_overkings_cmd_battlefield_PlayerSwallowedNotify(self, o, b):
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('targetId'))
        if o.get('targetName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PlayerSwallowedNotify#targetName")')
        b.writeString(o.get('targetName'))

    def write_ru_bdirect_overkings_cmd_battlefield_PoisonStateNotify(self, o, b):
        b.writeByte((1 if o.get('damagedByPoison') else 0))
        b.writeByte((1 if o.get('killedByPoison') else 0))
        b.writeInt(o.get('maxPoints'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if isnan_(o.get('roomPoints')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('roomPoints'))
        b.writeInt(o.get('selfPoints'))
        b.writeByte((1 if o.get('showWarningMessage') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_PveFinishedNotify(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_battlefield_ServiceExhaustionNotify(self, o, b):
        if o.get('exhaustion') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceExhaustionNotify#exhaustion")')
        b.writeInt(eid(o.get('exhaustion')))
        if not o.get('playerName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('playerName'))

    def write_ru_bdirect_overkings_cmd_battlefield_SetTutorialModeCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeByte((1 if o.get('turnOn') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_SiegeInfluenceNotify(self, o, b):
        b.writeInt(o.get('influence'))
        b.writeInt(o.get('maxInfluence'))

    def write_ru_bdirect_overkings_cmd_battlefield_SiegeInfoNotify(self, o, b):
        if not o.get('attackerClanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('attackerClanInfo'),b)
        if not o.get('defenderClanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('defenderClanInfo'),b)
        b.writeInt(o.get('influence'))
        b.writeInt(o.get('maxInfluence'))
        b.writeLong(o.get('timeLeft'))

    def write_ru_bdirect_overkings_cmd_battlefield_SorceressMicrogameNotify2(self, o, b):
        _loc3_ = 0
        if o.get('microgameStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SorceressMicrogameNotify2#microgameStatName")')
        b.writeInt(eid(o.get('microgameStatName')))
        if o.get('positions') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SorceressMicrogameNotify2#positions")')
        b.writeInt(len(o.get('positions') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('positions') or []):
            b.writeInt(o.get('positions')[_loc3_])
            _loc3_ += 1
        if o.get('runes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SorceressMicrogameNotify2#runes")')
        b.writeInt(len(o.get('runes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('runes') or []):
            b.writeInt(o.get('runes')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_battlefield_TestCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('type')):
            raise ValueError('new SerialException("Non-null constraint violation: TestCommand#type")')
        b.writeInt(o.get('type'))

    def write_ru_bdirect_overkings_cmd_battlefield_TournamentInfluenceNotify(self, o, b):
        b.writeInt(o.get('influence1'))
        b.writeInt(o.get('influence2'))
        b.writeInt(o.get('maxInfluence'))

    def write_ru_bdirect_overkings_cmd_battlefield_TournamentInfoNotify(self, o, b):
        b.writeInt(o.get('influence1'))
        b.writeInt(o.get('influence2'))
        b.writeInt(o.get('maxInfluence'))
        b.writeLong(o.get('timeLeft'))

    def write_ru_bdirect_overkings_cmd_battlefield_TournamentItemsNotify(self, o, b):
        if o.get('items') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentItemsNotify#items")')
        b.writeInt(len(o.get('items') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('items') or []):
            self.write_ru_bdirect_overkings_dto_items_ItemInstance(o.get('items')[_loc3_],b)
            _loc3_ += 1
        if o.get('visibleStats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentItemsNotify#visibleStats")')
        self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('visibleStats'),b)

    def write_ru_bdirect_overkings_cmd_battlefield_TracePath(self, o, b):
        _loc3_ = 0
        if not o.get('debugPoints'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('debugPoints') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('debugPoints') or []):
                self.write_ru_bdirect_overkings_dto_SerialPoint(o.get('debugPoints')[_loc3_],b)
                _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_TutorialPauseCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_UnitFocusableNotify(self, o, b):
        b.writeByte((1 if o.get('focusable') else 0))
        if isnan_(o.get('targetId')):
            raise ValueError('new SerialException("Non-null constraint violation: UnitFocusableNotify#targetId")')
        b.writeLong(o.get('targetId'))

    def write_ru_bdirect_overkings_cmd_battlefield_UnitStateNotify(self, o, b):
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('sourceId'))
        if o.get('state') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UnitStateNotify#state")')
        self.write_ru_bdirect_overkings_dto_battlefield_UnitState(o.get('state'),b)

    def write_ru_bdirect_overkings_cmd_battlefield_UpdateCharPositionNotify(self, o, b):
        b.writeInt(o.get('battlefieldSpeed'))
        if not o.get('fadeEffect'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeByte((1 if o.get('fadeEffect') else 0))
        if o.get('nodes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UpdateCharPositionNotify#nodes")')
        b.writeInt(len(o.get('nodes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('nodes') or []):
            self.write_ru_bdirect_overkings_dto_SerialPathNode(o.get('nodes')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('serverTime'))
        b.writeLong(o.get('sourceId'))

    def write_ru_bdirect_overkings_cmd_battlefield_UpdateWarstateNotify(self, o, b):
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('sourceId'))
        b.writeByte((1 if o.get('warstate') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_VisiblePrototypesNotify(self, o, b):
        _loc3_ = 0
        if o.get('itemPrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: VisiblePrototypesNotify#itemPrototypeIds")')
        b.writeInt(len(o.get('itemPrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('itemPrototypeIds') or []):
            b.writeLong(o.get('itemPrototypeIds')[_loc3_])
            _loc3_ += 1
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('sourceId'))
        if isnan_(o.get('suiteItemPrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('suiteItemPrototypeId'))
        if o.get('visiblePrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: VisiblePrototypesNotify#visiblePrototypeIds")')
        b.writeInt(len(o.get('visiblePrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('visiblePrototypeIds') or []):
            b.writeLong(o.get('visiblePrototypeIds')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_battlefield_WaitPlayersNotify(self, o, b):
        b.writeLong(o.get('maxWaitTime'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_AbilityInfoCommand(self, o, b):
        if o.get('abilityStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbilityInfoCommand#abilityStatName")')
        b.writeInt(eid(o.get('abilityStatName')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_AbilityInfoReply(self, o, b):
        _loc3_ = 0
        if o.get('abilityStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbilityInfoReply#abilityStatName")')
        b.writeInt(eid(o.get('abilityStatName')))
        if not o.get('baseStatNames'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('baseStatNames') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('baseStatNames') or []):
                b.writeInt(eid(o.get('baseStatNames')[_loc3_]))
                _loc3_ += 1
        if not o.get('microgameStats'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('microgameStats'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_AbilityItemStateNotify(self, o, b):
        b.writeByte((1 if o.get('enabled') else 0))
        if not o.get('isON'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeByte((1 if o.get('isON') else 0))
        if isnan_(o.get('itemPrototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbilityItemStateNotify#itemPrototypeId")')
        b.writeLong(o.get('itemPrototypeId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_AbilityStateNotify(self, o, b):
        if o.get('abilityStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbilityStateNotify#abilityStatName")')
        b.writeInt(eid(o.get('abilityStatName')))
        b.writeByte((1 if o.get('enabled') else 0))
        if not o.get('isON'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeByte((1 if o.get('isON') else 0))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo(self, o, b):
        if not o.get('abilityStatName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('abilityStatName')))
        if isnan_(o.get('actionTime')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('actionTime'))
        if o.get('change') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BuffInfo#change")')
        self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('change'),b)
        b.writeLong(o.get('creationTime'))
        b.writeByte((1 if o.get('debuff') else 0))
        b.writeByte((1 if o.get('flyMessage') else 0))
        if not o.get('groupName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('groupName')))
        b.writeLong(o.get('id'))
        if isnan_(o.get('prototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('prototypeId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_BuffNotify(self, o, b):
        if o.get('buff') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BuffNotify#buff")')
        self.write_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo(o.get('buff'),b)
        if not o.get('debugString'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('debugString'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('sourceId'))
        b.writeByte((1 if o.get('started') else 0))
        b.writeLong(o.get('targetId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_CastAbilityNotify(self, o, b):
        if o.get('abilityType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastAbilityNotify#abilityType")')
        b.writeInt(eid(o.get('abilityType')))
        b.writeInt(o.get('action'))
        b.writeLong(o.get('castId'))
        if isnan_(o.get('cooldownTime')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('cooldownTime'))
        if isnan_(o.get('itemPrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('itemPrototypeId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if isnan_(o.get('prepareTime')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('prepareTime'))
        if not o.get('procInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_battlefield_ProcAbilityInfo(o.get('procInfo'),b)
        b.writeByte((1 if o.get('showInChat') else 0))
        b.writeLong(o.get('sourceId'))
        b.writeLong(o.get('t'))
        if isnan_(o.get('targetId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('targetId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_CastAbilityRequest(self, o, b):
        if o.get('abilityStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastAbilityRequest#abilityStatName")')
        b.writeInt(eid(o.get('abilityStatName')))
        b.writeByte((1 if o.get('forceSelf') else 0))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_CastImmuneNotify(self, o, b):
        if o.get('abilityStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastImmuneNotify#abilityStatName")')
        b.writeInt(eid(o.get('abilityStatName')))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('sourceId'))
        b.writeLong(o.get('targetId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_ConsumeAbilityRequest(self, o, b):
        b.writeByte((1 if o.get('forceSelf') else 0))
        if isnan_(o.get('itemPrototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: ConsumeAbilityRequest#itemPrototypeId")')
        b.writeLong(o.get('itemPrototypeId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_DamageNotify(self, o, b):
        if o.get('abilityStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DamageNotify#abilityStatName")')
        b.writeInt(eid(o.get('abilityStatName')))
        b.writeByte((1 if o.get('areaEffect') else 0))
        b.writeLong(o.get('castId'))
        b.writeInt(o.get('damage'))
        if o.get('damageType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DamageNotify#damageType")')
        b.writeInt(eid(o.get('damageType')))
        if not o.get('debugString'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('debugString'))
        b.writeByte((1 if o.get('isDot') else 0))
        b.writeByte((1 if o.get('isHeal') else 0))
        if isnan_(o.get('itemPrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('itemPrototypeId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if not o.get('procInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_battlefield_ProcAbilityInfo(o.get('procInfo'),b)
        b.writeInt(o.get('resistedDamage'))
        b.writeInt(o.get('result'))
        b.writeLong(o.get('sourceId'))
        b.writeLong(o.get('targetId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_DotInfo(self, o, b):
        if o.get('abilityStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DotInfo#abilityStatName")')
        b.writeInt(eid(o.get('abilityStatName')))
        b.writeLong(o.get('creationTime'))
        b.writeLong(o.get('id'))
        b.writeByte((1 if o.get('positive') else 0))
        if isnan_(o.get('prototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('prototypeId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_DotNotify(self, o, b):
        if o.get('dot') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DotNotify#dot")')
        self.write_ru_bdirect_overkings_cmd_battlefield_ability_DotInfo(o.get('dot'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('sourceId'))
        b.writeByte((1 if o.get('started') else 0))
        b.writeLong(o.get('targetId'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_SpendItemNotify(self, o, b):
        if isnan_(o.get('itemPrototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: SpendItemNotify#itemPrototypeId")')
        b.writeLong(o.get('itemPrototypeId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('sourceId'))

    def write_ru_bdirect_overkings_cmd_castles_CastleAuctionOutbidNotify(self, o, b):
        if o.get('castle') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleAuctionOutbidNotify#castle")')
        self.write_ru_bdirect_overkings_dto_castles_CastleImmutableDto(o.get('castle'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_castles_CastleBankOverflowNotify(self, o, b):
        if o.get('castle') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleBankOverflowNotify#castle")')
        self.write_ru_bdirect_overkings_dto_castles_CastleImmutableDto(o.get('castle'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_castles_CastleNotify(self, o, b):
        if o.get('castle') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleNotify#castle")')
        self.write_ru_bdirect_overkings_dto_castles_CastleImmutableDto(o.get('castle'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_castles_CastleSiegeFightStartedNotify(self, o, b):
        b.writeByte((1 if o.get('attacker') else 0))
        if o.get('castle') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleSiegeFightStartedNotify#castle")')
        self.write_ru_bdirect_overkings_dto_castles_CastleImmutableDto(o.get('castle'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_castles_CastleSiegeNotify(self, o, b):
        if not o.get('attacker'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('attacker'),b)
        if o.get('castle') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleSiegeNotify#castle")')
        self.write_ru_bdirect_overkings_dto_castles_CastleImmutableDto(o.get('castle'),b)
        if not o.get('defender'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('defender'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_castles_CastleSiegeResolvedNotify(self, o, b):
        if not o.get('attacker'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('attacker'),b)
        b.writeByte((1 if o.get('captured') else 0))
        if o.get('castle') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleSiegeResolvedNotify#castle")')
        self.write_ru_bdirect_overkings_dto_castles_CastleImmutableDto(o.get('castle'),b)
        if not o.get('defender'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('defender'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_castles_CastleSiegeStartedNotify(self, o, b):
        if not o.get('attacker'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('attacker'),b)
        if o.get('castle') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleSiegeStartedNotify#castle")')
        self.write_ru_bdirect_overkings_dto_castles_CastleImmutableDto(o.get('castle'),b)
        if not o.get('defender'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('defender'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_castles_ResourcePointAuctionCompletedNotify(self, o, b):
        b.writeByte((1 if o.get('attacker') else 0))
        b.writeLong(o.get('fightDelay'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if o.get('resourcePointName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointAuctionCompletedNotify#resourcePointName")')
        b.writeString(o.get('resourcePointName'))

    def write_ru_bdirect_overkings_cmd_castles_ResourcePointAuctionOutbidNotify(self, o, b):
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if o.get('resourcePointName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointAuctionOutbidNotify#resourcePointName")')
        b.writeString(o.get('resourcePointName'))

    def write_ru_bdirect_overkings_cmd_castles_ResourcePointCaptureResolvedNotify(self, o, b):
        b.writeByte((1 if o.get('captured') else 0))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if o.get('resourcePointBattlefieldId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointCaptureResolvedNotify#resourcePointBattlefieldId")')
        self.write_lmbrd_core_ServiceId(o.get('resourcePointBattlefieldId'),b)
        if o.get('resourcePointName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointCaptureResolvedNotify#resourcePointName")')
        b.writeString(o.get('resourcePointName'))

    def write_ru_bdirect_overkings_cmd_castles_ResourcePointPillageResolvedNotify(self, o, b):
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeByte((1 if o.get('pillaged') else 0))
        if o.get('resourcePointBattlefieldId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointPillageResolvedNotify#resourcePointBattlefieldId")')
        self.write_lmbrd_core_ServiceId(o.get('resourcePointBattlefieldId'),b)
        if o.get('resourcePointName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointPillageResolvedNotify#resourcePointName")')
        b.writeString(o.get('resourcePointName'))

    def write_ru_bdirect_overkings_cmd_castles_ResourcePointPillageStartedNotify(self, o, b):
        b.writeByte((1 if o.get('attacker') else 0))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if o.get('resourcePointName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointPillageStartedNotify#resourcePointName")')
        b.writeString(o.get('resourcePointName'))

    def write_ru_bdirect_overkings_cmd_charprofile_CharDeletedNotify(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_charprofile_CharDeletionCanceledNotify(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_charprofile_FirstMonsterKillNotify(self, o, b):
        if isnan_(o.get('monsterPrototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: FirstMonsterKillNotify#monsterPrototypeId")')
        b.writeLong(o.get('monsterPrototypeId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GenerateNameCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GenerateNameReply(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GenerateNameReply#name")')
        b.writeString(o.get('name'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GetBossPointsCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GetBossPointsReply(self, o, b):
        if isnan_(o.get('bossDropLockedUntil')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('bossDropLockedUntil'))
        b.writeInt(o.get('maximum'))
        b.writeInt(o.get('points'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GetCharacterOperationsCommand(self, o, b):
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetCharacterOperationsCommand#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GetCharacterOperationsReply(self, o, b):
        if not o.get('clanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('clanInfo'),b)
        b.writeLong(o.get('dealerBalance'))
        if o.get('operations') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetCharacterOperationsReply#operations")')
        b.writeInt(len(o.get('operations') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('operations') or []):
            b.writeInt(eid(o.get('operations')[_loc3_]))
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GetDealerBalanceCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GetDealerBalanceReply(self, o, b):
        b.writeLong(o.get('balance'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GetPublicCharacterInfoCommand(self, o, b):
        if isnan_(o.get('charId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('charId'))
        if not o.get('charName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('charName'))
        b.writeByte((1 if o.get('observing') else 0))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GetPublicCharacterInfoReply(self, o, b):
        _loc3_ = 0
        if not o.get('backgroundGift'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_chars_BackgroundProfileGiftDto(o.get('backgroundGift'),b)
        if o.get('buffs') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPublicCharacterInfoReply#buffs")')
        b.writeInt(len(o.get('buffs') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('buffs') or []):
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('buffs')[_loc3_],b)
            _loc3_ += 1
        if o.get('character') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPublicCharacterInfoReply#character")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterPublic(o.get('character'),b)
        if not o.get('clanMemberInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanMemberInfo(o.get('clanMemberInfo'),b)
        if o.get('equipment') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPublicCharacterInfoReply#equipment")')
        b.writeInt(len(o.get('equipment') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('equipment') or []):
            self.write_ru_bdirect_overkings_dto_items_BaggedItem(o.get('equipment')[_loc3_],b)
            _loc3_ += 1
        if o.get('gifts') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPublicCharacterInfoReply#gifts")')
        b.writeInt(len(o.get('gifts') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('gifts') or []):
            self.write_ru_bdirect_overkings_dto_chars_ProfileGiftDto(o.get('gifts')[_loc3_],b)
            _loc3_ += 1
        if o.get('progressInfo') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPublicCharacterInfoReply#progressInfo")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterProgressInfo(o.get('progressInfo'),b)
        if o.get('pvpStats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPublicCharacterInfoReply#pvpStats")')
        self.write_ru_bdirect_overkings_dto_chars_PvPStats(o.get('pvpStats'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPublicCharacterInfoReply#stats")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterStatsDto(o.get('stats'),b)
        if not o.get('tournamentRatings'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('tournamentRatings') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('tournamentRatings') or []):
                self.write_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfo(o.get('tournamentRatings')[_loc3_],b)
                _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_charprofile_GetPvPStatsCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_GetPvPStatsReply(self, o, b):
        if o.get('progressInfo') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPvPStatsReply#progressInfo")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterProgressInfo(o.get('progressInfo'),b)
        if o.get('pvpStats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPvPStatsReply#pvpStats")')
        self.write_ru_bdirect_overkings_dto_chars_PvPStats(o.get('pvpStats'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetPvPStatsReply#stats")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterStatsDto(o.get('stats'),b)

    def write_ru_bdirect_overkings_cmd_charprofile_GetRegisteredCharactersReply(self, o, b):
        if o.get('characters') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetRegisteredCharactersReply#characters")')
        b.writeInt(len(o.get('characters') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('characters') or []):
            self.write_ru_bdirect_overkings_dto_chars_CharacterInfo(o.get('characters')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('onlineCount'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_ProfileGiftReceivedNotify(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_charprofile_ReceivedMoneyTransferNotify(self, o, b):
        b.writeLong(o.get('amount'))
        if o.get('dealerName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ReceivedMoneyTransferNotify#dealerName")')
        b.writeString(o.get('dealerName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_charprofile_RegisterCharacterCommand(self, o, b):
        if o.get('clazz') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RegisterCharacterCommand#clazz")')
        b.writeInt(eid(o.get('clazz')))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RegisterCharacterCommand#name")')
        b.writeString(o.get('name'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_RegisterCharacterReply(self, o, b):
        if o.get('character') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RegisterCharacterReply#character")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterInfo(o.get('character'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_SetAutoConsumeCommand(self, o, b):
        if o.get('autoConsumePrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SetAutoConsumeCommand#autoConsumePrototypeIds")')
        b.writeInt(len(o.get('autoConsumePrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('autoConsumePrototypeIds') or []):
            b.writeLong(o.get('autoConsumePrototypeIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_SetCostumeCommand(self, o, b):
        if isnan_(o.get('itemId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_charprofile_StatsChangeNotify(self, o, b):
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatsChangeNotify#stats")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterStatsDto(o.get('stats'),b)

    def write_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfo(self, o, b):
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRatingInfo#league")')
        b.writeByte(eid(o.get('league')))
        b.writeInt(o.get('rating'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRatingInfo#type")')
        b.writeByte(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfos(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_charprofile_TransferMoneyCommand(self, o, b):
        b.writeLong(o.get('amount'))
        if isnan_(o.get('charId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('charId'))
        if not o.get('charName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('charName'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chars_GetTooltipCharacterInfoCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetTooltipCharacterInfoCommand#charId")')
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chars_GetTooltipCharacterInfoReply(self, o, b):
        if o.get('characterInfo') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetTooltipCharacterInfoReply#characterInfo")')
        self.write_ru_bdirect_overkings_dto_chars_TooltipCharacterInfo(o.get('characterInfo'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chars_achieve_ClanAwardGainedNotify(self, o, b):
        if o.get('awardedClans') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanAwardGainedNotify#awardedClans")')
        b.writeInt(len(o.get('awardedClans') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('awardedClans') or []):
            self.write_ru_bdirect_overkings_dto_clans_ClanAwardOwner(o.get('awardedClans')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_chars_achieve_ConcurrentAchieveNotify(self, o, b):
        b.writeLong(o.get('expireTime'))
        if o.get('group') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveNotify#group")')
        self.write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveGroupDto(o.get('group'),b)
        b.writeInt(o.get('level'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveNotify#name")')
        b.writeInt(eid(o.get('name')))
        b.writeInt(o.get('previousLevel'))

    def write_ru_bdirect_overkings_cmd_chars_achieve_EliteAchieveGainedNotify(self, o, b):
        if o.get('characterName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EliteAchieveGainedNotify#characterName")')
        b.writeString(o.get('characterName'))
        if not o.get('concurrentAchieveName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('concurrentAchieveName')))
        b.writeInt(o.get('level'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if not o.get('progressAchieveName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('progressAchieveName')))

    def write_ru_bdirect_overkings_cmd_chars_achieve_ProgressAchieveDroppedNotify(self, o, b):
        if o.get('achieveName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveDroppedNotify#achieveName")')
        b.writeInt(eid(o.get('achieveName')))

    def write_ru_bdirect_overkings_cmd_chars_achieve_ProgressAchieveNotify(self, o, b):
        if o.get('achieve') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveNotify#achieve")')
        self.write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveDto(o.get('achieve'),b)
        if o.get('group') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveNotify#group")')
        self.write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveGroupDto(o.get('group'),b)
        b.writeInt(o.get('level'))

    def write_ru_bdirect_overkings_cmd_chars_events_CharDefendLevelChangedNotify(self, o, b):
        b.writeByte((1 if o.get('dropToDefault') else 0))
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharDefendLevelChangedNotify#stats")')
        self.write_ru_bdirect_overkings_dto_chars_PvPStats(o.get('stats'),b)

    def write_ru_bdirect_overkings_cmd_chars_events_CharEventNotify(self, o, b):
        if o.get('charEvent') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharEventNotify#charEvent")')
        self.write_ru_bdirect_overkings_dto_chars_events_CharEvent(o.get('charEvent'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_chars_events_CrisisEventNotify(self, o, b):
        if o.get('eventType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CrisisEventNotify#eventType")')
        b.writeInt(eid(o.get('eventType')))
        if o.get('ids') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CrisisEventNotify#ids")')
        b.writeInt(len(o.get('ids') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('ids') or []):
            b.writeLong(o.get('ids')[_loc3_])
            _loc3_ += 1
        b.writeByte((1 if o.get('unsubscribable') else 0))

    def write_ru_bdirect_overkings_cmd_chars_events_FollowedCrisisEventCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chars_events_StopCrisisEventCommand(self, o, b):
        if o.get('eventType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StopCrisisEventCommand#eventType")')
        b.writeInt(eid(o.get('eventType')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chat_AdminDampNotify(self, o, b):
        if not o.get('channelType'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('channelType')))
        if not o.get('dampLevel'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('dampLevel')))
        if not o.get('dampReason'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('dampReason'))
        b.writeLong(o.get('dampRemained'))
        if not o.get('damperName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('damperName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_chat_BattlefieldChannelEnterNotify(self, o, b):
        if o.get('users') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldChannelEnterNotify#users")')
        b.writeInt(len(o.get('users') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('users') or []):
            self.write_ru_bdirect_overkings_dto_chat_ChannelUser(o.get('users')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_chat_BattlefieldChannelLeaveNotify(self, o, b):
        if o.get('charIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldChannelLeaveNotify#charIds")')
        b.writeInt(len(o.get('charIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('charIds') or []):
            self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_chat_ChannelEnterNotify(self, o, b):
        if o.get('channelLocator') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelEnterNotify#channelLocator")')
        self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('channelLocator'),b)
        if o.get('user') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelEnterNotify#user")')
        self.write_ru_bdirect_overkings_dto_chat_ChannelUser(o.get('user'),b)

    def write_ru_bdirect_overkings_cmd_chat_ChannelLeaveNotify(self, o, b):
        if o.get('channelLocator') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelLeaveNotify#channelLocator")')
        self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('channelLocator'),b)
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelLeaveNotify#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)

    def write_ru_bdirect_overkings_cmd_chat_ChannelStateNotify(self, o, b):
        if o.get('channel') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelStateNotify#channel")')
        self.write_ru_bdirect_overkings_dto_chat_ChatChannelDto(o.get('channel'),b)

    def write_ru_bdirect_overkings_cmd_chat_ChannelUserDampenedNotify(self, o, b):
        if o.get('channelLocator') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUserDampenedNotify#channelLocator")')
        self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('channelLocator'),b)
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUserDampenedNotify#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)

    def write_ru_bdirect_overkings_cmd_chat_ChannelUserNameChangeNotify(self, o, b):
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUserNameChangeNotify#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)
        if o.get('newName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUserNameChangeNotify#newName")')
        b.writeString(o.get('newName'))

    def write_ru_bdirect_overkings_cmd_chat_ChannelUserStateChangeNotify(self, o, b):
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUserStateChangeNotify#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)
        if o.get('info') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUserStateChangeNotify#info")')
        self.write_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo(o.get('info'),b)

    def write_ru_bdirect_overkings_cmd_chat_ChatMessageNotify(self, o, b):
        if o.get('channelLocator') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatMessageNotify#channelLocator")')
        self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('channelLocator'),b)
        if o.get('message') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatMessageNotify#message")')
        self.write_ru_bdirect_overkings_dto_chat_ChatMessage(o.get('message'),b)

    def write_ru_bdirect_overkings_cmd_chat_OpenExternalPrivateChannelCommand(self, o, b):
        if o.get('externalAccountId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OpenExternalPrivateChannelCommand#externalAccountId")')
        b.writeString(o.get('externalAccountId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chat_OpenPrivateChannelCommand(self, o, b):
        if o.get('charName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OpenPrivateChannelCommand#charName")')
        b.writeString(o.get('charName'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chat_OpenPrivateChannelReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OpenPrivateChannelReply#result")')
        b.writeInt(eid(o.get('result')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chat_PlayerDampNotify(self, o, b):
        b.writeLong(o.get('dampRemained'))
        if not o.get('damperName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('damperName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_chat_SendMessageCommand(self, o, b):
        if o.get('channelLocator') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SendMessageCommand#channelLocator")')
        self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('channelLocator'),b)
        if o.get('message') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SendMessageCommand#message")')
        b.writeString(o.get('message'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chat_SendMessageReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SendMessageReply#result")')
        b.writeInt(eid(o.get('result')))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('timeStamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('timeStamp'))

    def write_ru_bdirect_overkings_cmd_chat_SubscribeCommand(self, o, b):
        if o.get('locators') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SubscribeCommand#locators")')
        b.writeInt(len(o.get('locators') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locators') or []):
            self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('locators')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chat_SubscribeReply(self, o, b):
        if o.get('badLocators') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SubscribeReply#badLocators")')
        b.writeInt(len(o.get('badLocators') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('badLocators') or []):
            self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('badLocators')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_chat_SwitchHelpSubChannelCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('subId'))

    def write_ru_bdirect_overkings_cmd_chat_SwitchSubChannelCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('subId'))

    def write_ru_bdirect_overkings_cmd_chat_UnsubscribeCommand(self, o, b):
        if o.get('channelLocator') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UnsubscribeCommand#channelLocator")')
        self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('channelLocator'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanChangeMemberRoleCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanChangeMemberRoleCommand#charId")')
        b.writeLong(o.get('charId'))
        if isnan_(o.get('roleId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanChangeMemberRoleCommand#roleId")')
        b.writeLong(o.get('roleId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanChangeRelationCommand(self, o, b):
        if isnan_(o.get('relatedClanId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanChangeRelationCommand#relatedClanId")')
        b.writeLong(o.get('relatedClanId'))
        if o.get('relationType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanChangeRelationCommand#relationType")')
        b.writeInt(eid(o.get('relationType')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanDonatePlatinumCommand(self, o, b):
        b.writeLong(o.get('amount'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanEmblemChangeNotify(self, o, b):
        if isnan_(o.get('emblemId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanEmblemChangeNotify#emblemId")')
        b.writeInt(o.get('emblemId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanGetNextLevelCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanGetNextLevelReply(self, o, b):
        if not o.get('level'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanLevelDto(o.get('level'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanInvitationCommand(self, o, b):
        if isnan_(o.get('charId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('charId'))
        if not o.get('charName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('charName'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanInvitationNotify(self, o, b):
        if o.get('clan') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanInvitationNotify#clan")')
        self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('clan'),b)
        b.writeByte((1 if o.get('noInsignia') else 0))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if isnan_(o.get('proposalId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('proposalId'))
        b.writeLong(o.get('proposerId'))
        if o.get('proposerName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanInvitationNotify#proposerName")')
        b.writeString(o.get('proposerName'))
        b.writeLong(o.get('timeUntilMayJoin'))

    def write_ru_bdirect_overkings_cmd_clan_ClanInvitationResponseCommand(self, o, b):
        if isnan_(o.get('proposalId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanInvitationResponseCommand#proposalId")')
        b.writeLong(o.get('proposalId'))
        b.writeInt(o.get('seqId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanInvitationResponseCommand#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_clan_ClanInvitationResponseNotify(self, o, b):
        if o.get('inviteeName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanInvitationResponseNotify#inviteeName")')
        b.writeString(o.get('inviteeName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('respondedProposalId'))
        b.writeByte((1 if o.get('success') else 0))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanInvitationResponseNotify#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_clan_ClanKickCommand(self, o, b):
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanLeaveCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanLevelUpCommand(self, o, b):
        b.writeInt(o.get('expectedNewLevel'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanLevelUpNotify(self, o, b):
        b.writeByte((1 if o.get('isMaxLevel') else 0))
        b.writeInt(o.get('newLevel'))
        b.writeInt(o.get('newMaxSize'))

    def write_ru_bdirect_overkings_cmd_clan_ClanMemberJoinedNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberJoinedNotify#charId")')
        b.writeLong(o.get('charId'))
        if o.get('charName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberJoinedNotify#charName")')
        b.writeString(o.get('charName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_clan_ClanMemberKickedNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberKickedNotify#charId")')
        b.writeLong(o.get('charId'))
        if o.get('charName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberKickedNotify#charName")')
        b.writeString(o.get('charName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_clan_ClanMemberLeftNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberLeftNotify#charId")')
        b.writeLong(o.get('charId'))
        if o.get('charName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberLeftNotify#charName")')
        b.writeString(o.get('charName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_clan_ClanMemberNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberNotify#charId")')
        b.writeLong(o.get('charId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_clan_ClanMemberRoleChangedNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberRoleChangedNotify#charId")')
        b.writeLong(o.get('charId'))
        if o.get('newRole') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberRoleChangedNotify#newRole")')
        self.write_ru_bdirect_overkings_dto_clans_ClanRoleDto(o.get('newRole'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_clan_ClanMemberStateNotify(self, o, b):
        if o.get('clanInfo') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberStateNotify#clanInfo")')
        self.write_ru_bdirect_overkings_dto_clans_ClanMemberInfo(o.get('clanInfo'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_clan_ClanModifyRoleCommand(self, o, b):
        if o.get('description') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanModifyRoleCommand#description")')
        b.writeString(o.get('description'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanModifyRoleCommand#name")')
        b.writeString(o.get('name'))
        if o.get('permissions') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanModifyRoleCommand#permissions")')
        b.writeInt(len(o.get('permissions') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('permissions') or []):
            b.writeInt(eid(o.get('permissions')[_loc3_]))
            _loc3_ += 1
        if isnan_(o.get('roleId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanModifyRoleCommand#roleId")')
        b.writeLong(o.get('roleId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_ClanNameChangedNotify(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanNameChangedNotify#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_cmd_clan_ClanRelationsChangedNotify(self, o, b):
        if o.get('changes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanRelationsChangedNotify#changes")')
        self.write_ru_bdirect_overkings_dto_relations_ClanRelations(o.get('changes'),b)

    def write_ru_bdirect_overkings_cmd_clan_ClanRoleModifiedNotify(self, o, b):
        if o.get('role') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanRoleModifiedNotify#role")')
        self.write_ru_bdirect_overkings_dto_clans_ClanRoleDto(o.get('role'),b)

    def write_ru_bdirect_overkings_cmd_clan_ClanStatusChangedNotify(self, o, b):
        b.writeLong(o.get('newValue'))

    def write_ru_bdirect_overkings_cmd_clan_ClanTransferStatusCommand(self, o, b):
        b.writeLong(o.get('amount'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_GetFullClanInfoCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_GetFullClanInfoReply(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('diamondTax'))
        b.writeLong(o.get('diamonds'))
        b.writeByte((1 if o.get('isMaxLevel') else 0))
        if o.get('members') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetFullClanInfoReply#members")')
        b.writeInt(len(o.get('members') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('members') or []):
            self.write_ru_bdirect_overkings_dto_clans_ClanMembersListItem(o.get('members')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('moneyTax'))
        if o.get('ownedCastles') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetFullClanInfoReply#ownedCastles")')
        b.writeInt(len(o.get('ownedCastles') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('ownedCastles') or []):
            self.write_ru_bdirect_overkings_dto_castles_CastleLiteDto(o.get('ownedCastles')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        if o.get('roles') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetFullClanInfoReply#roles")')
        b.writeInt(len(o.get('roles') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('roles') or []):
            self.write_ru_bdirect_overkings_dto_clans_ClanRoleDto(o.get('roles')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('seqId'))
        b.writeLong(o.get('statusPoints'))

    def write_ru_bdirect_overkings_cmd_clan_GetPublicClanInfoCommand(self, o, b):
        b.writeLong(o.get('clanId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_GetPublicClanInfoReply(self, o, b):
        if not o.get('clanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_PublicClanInfo(o.get('clanInfo'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_SetClanTaxesCommand(self, o, b):
        b.writeInt(o.get('diamondPercent'))
        b.writeInt(o.get('moneyPercent'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_clan_SetPersonalDiamondTaxCommand(self, o, b):
        if isnan_(o.get('percents')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('percents'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetCharId')):
            raise ValueError('new SerialException("Non-null constraint violation: SetPersonalDiamondTaxCommand#targetCharId")')
        b.writeLong(o.get('targetCharId'))

    def write_ru_bdirect_overkings_cmd_craft_SkillChangedNotify(self, o, b):
        b.writeInt(o.get('newSkill'))
        b.writeInt(o.get('oldSkill'))
        if o.get('profession') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkillChangedNotify#profession")')
        b.writeInt(eid(o.get('profession')))

    def write_ru_bdirect_overkings_cmd_dailylogin_DailyLoginGiftInfoCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_dailylogin_DailyLoginGiftInfoReply(self, o, b):
        _loc3_ = 0
        if o.get('items') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DailyLoginGiftInfoReply#items")')
        b.writeInt(len(o.get('items') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('items') or []):
            self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('items')[_loc3_],b)
            _loc3_ += 1
        b.writeLong(o.get('nextGiftDelay'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_dailylogin_ReceiveDailyLoginGiftCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_dailylogin_ReceiveDailyLoginGiftReply(self, o, b):
        b.writeLong(o.get('dailyLoginBonusNextGiftDelay'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_duel_DuelInvitationCommand(self, o, b):
        b.writeByte((1 if o.get('group') else 0))
        if isnan_(o.get('inviteeId')):
            raise ValueError('new SerialException("Non-null constraint violation: DuelInvitationCommand#inviteeId")')
        b.writeLong(o.get('inviteeId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_duel_DuelInvitationNotify(self, o, b):
        b.writeByte((1 if o.get('group') else 0))
        if o.get('inviterName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DuelInvitationNotify#inviterName")')
        b.writeString(o.get('inviterName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if isnan_(o.get('proposalId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('proposalId'))
        b.writeLong(o.get('proposerId'))

    def write_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseCommand(self, o, b):
        if isnan_(o.get('proposalId')):
            raise ValueError('new SerialException("Non-null constraint violation: DuelInvitationResponseCommand#proposalId")')
        b.writeLong(o.get('proposalId'))
        b.writeInt(o.get('seqId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DuelInvitationResponseCommand#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseNotify(self, o, b):
        b.writeByte((1 if o.get('group') else 0))
        if o.get('inviteeName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DuelInvitationResponseNotify#inviteeName")')
        b.writeString(o.get('inviteeName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('respondedProposalId'))
        if not o.get('ticket'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_services_ServiceInstanceId(o.get('ticket'),b)
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DuelInvitationResponseNotify#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_duel_DuelInvitationResponseReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('ticket') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DuelInvitationResponseReply#ticket")')
        self.write_ru_bdirect_overkings_dto_services_ServiceInstanceId(o.get('ticket'),b)

    def write_ru_bdirect_overkings_cmd_duel_DuelJoinNotify(self, o, b):
        if o.get('ticket') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DuelJoinNotify#ticket")')
        self.write_ru_bdirect_overkings_dto_services_ServiceInstanceId(o.get('ticket'),b)

    def write_ru_bdirect_overkings_cmd_error_CommandErrorReply(self, o, b):
        if not o.get('additionalInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write(o.get('additionalInfo'),b)
        if o.get('code') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CommandErrorReply#code")')
        b.writeInt(eid(o.get('code')))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if not o.get('subCode'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('subCode')))
        b.writeLong(o.get('timestamp'))

    def write_ru_bdirect_overkings_cmd_error_StringsArray(self, o, b):
        _loc3_ = 0
        if o.get('values') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StringsArray#values")')
        b.writeInt(len(o.get('values') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('values') or []):
            b.writeString(o.get('values')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_fort_AbstractUpgradeCastleCommand(self, o, b):
        b.writeInt(o.get('expectedLevel'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_fort_CastleFortStateChangedNotify(self, o, b):
        if o.get('state') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleFortStateChangedNotify#state")')
        self.write_ru_bdirect_overkings_dto_fort_CastleFortState(o.get('state'),b)

    def write_ru_bdirect_overkings_cmd_fort_GetCastleStateCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_fort_GetCastleStateReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if not o.get('state'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_fort_CastleFortState(o.get('state'),b)

    def write_ru_bdirect_overkings_cmd_fort_SetGuardEnabledCommand(self, o, b):
        b.writeByte((1 if o.get('enabled') else 0))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_fort_UpgradeCastleCommand(self, o, b):
        b.writeInt(o.get('expectedLevel'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_fort_UpgradeCastleGuardCommand(self, o, b):
        b.writeInt(o.get('expectedLevel'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_fort_UpgradeResourcePointCommand(self, o, b):
        b.writeInt(o.get('expectedLevel'))
        if isnan_(o.get('resourcePointId')):
            raise ValueError('new SerialException("Non-null constraint violation: UpgradeResourcePointCommand#resourcePointId")')
        b.writeLong(o.get('resourcePointId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_fort_UpgradeResourceProductivityCommand(self, o, b):
        b.writeInt(o.get('expectedLevel'))
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: UpgradeResourceProductivityCommand#prototypeId")')
        b.writeLong(o.get('prototypeId'))
        if isnan_(o.get('resourcePointId')):
            raise ValueError('new SerialException("Non-null constraint violation: UpgradeResourceProductivityCommand#resourcePointId")')
        b.writeLong(o.get('resourcePointId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_gifts_AbstractGiftCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractGiftCommand#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)

    def write_ru_bdirect_overkings_cmd_gifts_ReceiveGiftCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ReceiveGiftCommand#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)

    def write_ru_bdirect_overkings_cmd_gifts_ViewGiftCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ViewGiftCommand#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)

    def write_ru_bdirect_overkings_cmd_gifts_ViewGiftReply(self, o, b):
        _loc3_ = 0
        if not o.get('items'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('items') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('items') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('items')[_loc3_],b)
                _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_group_GroupInvitationCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupInvitationCommand#charId")')
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_group_GroupInvitationNotify(self, o, b):
        b.writeByte((1 if o.get('difficultyActivated') else 0))
        if o.get('inviterName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupInvitationNotify#inviterName")')
        b.writeString(o.get('inviterName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if isnan_(o.get('proposalId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('proposalId'))
        b.writeLong(o.get('proposerId'))

    def write_ru_bdirect_overkings_cmd_group_GroupInvitationResponseCommand(self, o, b):
        if isnan_(o.get('proposalId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupInvitationResponseCommand#proposalId")')
        b.writeLong(o.get('proposalId'))
        b.writeInt(o.get('seqId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupInvitationResponseCommand#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_group_GroupInvitationResponseNotify(self, o, b):
        if o.get('inviteeName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupInvitationResponseNotify#inviteeName")')
        b.writeString(o.get('inviteeName'))
        if o.get('inviterName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupInvitationResponseNotify#inviterName")')
        b.writeString(o.get('inviterName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('respondedProposalId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupInvitationResponseNotify#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_group_GroupKickCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupKickCommand#charId")')
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_group_GroupKickNotify(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_group_GroupLeaveCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_group_GroupMemberBossDropLockedNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberBossDropLockedNotify#charId")')
        b.writeLong(o.get('charId'))
        b.writeLong(o.get('untilTime'))

    def write_ru_bdirect_overkings_cmd_group_GroupMemberChangedCostumeNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberChangedCostumeNotify#charId")')
        b.writeLong(o.get('charId'))
        if isnan_(o.get('costumePrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('costumePrototypeId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_group_GroupMemberChangedLookNotify(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberChangedLookNotify#charId")')
        b.writeLong(o.get('charId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if o.get('visiblePrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberChangedLookNotify#visiblePrototypeIds")')
        b.writeInt(len(o.get('visiblePrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('visiblePrototypeIds') or []):
            b.writeLong(o.get('visiblePrototypeIds')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_group_GroupMemberChangedServiceNotify(self, o, b):
        if not o.get('battlefieldKind'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('battlefieldKind')))
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberChangedServiceNotify#charId")')
        b.writeLong(o.get('charId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if not o.get('servicePoint'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePoint'),b)

    def write_ru_bdirect_overkings_cmd_group_GroupMemberJoinedNotify(self, o, b):
        if o.get('member') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberJoinedNotify#member")')
        self.write_ru_bdirect_overkings_dto_chars_GroupMember(o.get('member'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_group_GroupMemberLeftNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberLeftNotify#charId")')
        b.writeLong(o.get('charId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_group_GroupMemberMovedNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberMovedNotify#charId")')
        b.writeLong(o.get('charId'))
        b.writeLong(o.get('duration'))
        if isnan_(o.get('locationId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberMovedNotify#locationId")')
        b.writeInt(o.get('locationId'))
        if isnan_(o.get('nodeId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberMovedNotify#nodeId")')
        b.writeInt(o.get('nodeId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_group_GroupMemberPromotedNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberPromotedNotify#charId")')
        b.writeLong(o.get('charId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_group_GroupMemberStateNotify(self, o, b):
        if o.get('group') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupMemberStateNotify#group")')
        self.write_ru_bdirect_overkings_dto_chars_GroupInfo(o.get('group'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_group_GroupPromoteCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupPromoteCommand#charId")')
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_interactions_SetInteractionRestrictionCommand(self, o, b):
        _loc3_ = 0
        if o.get('restrictions') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SetInteractionRestrictionCommand#restrictions")')
        b.writeInt(len(o.get('restrictions') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('restrictions') or []):
            self.write_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionDto(o.get('restrictions')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_AbstractMoveItemsCommand(self, o, b):
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractMoveItemsCommand#bagId")')
        b.writeLong(o.get('bagId'))
        if isnan_(o.get('bagOrder')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeByte(o.get('bagOrder'))
        b.writeInt(o.get('count'))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractMoveItemsCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ContainersDiffNotify(self, o, b):
        if o.get('diff') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ContainersDiffNotify#diff")')
        self.write_ru_bdirect_overkings_dto_items_ContainersDiff(o.get('diff'),b)

    def write_ru_bdirect_overkings_cmd_itemizer_CooldownInfo(self, o, b):
        if not o.get('abilityName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('abilityName')))
        b.writeLong(o.get('currentTime'))
        b.writeLong(o.get('duration'))
        if isnan_(o.get('groupId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('groupId'))
        if isnan_(o.get('itemPrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('itemPrototypeId'))
        b.writeByte((1 if o.get('paused') else 0))
        b.writeLong(o.get('startTime'))

    def write_ru_bdirect_overkings_cmd_itemizer_CooldownNotify(self, o, b):
        if o.get('cooldownInfo') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CooldownNotify#cooldownInfo")')
        self.write_ru_bdirect_overkings_cmd_itemizer_CooldownInfo(o.get('cooldownInfo'),b)

    def write_ru_bdirect_overkings_cmd_itemizer_DestroyItemCommand(self, o, b):
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ElixirActionNotify(self, o, b):
        b.writeLong(o.get('currentTime'))
        b.writeLong(o.get('duration'))
        if isnan_(o.get('prototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('prototypeId'))
        if o.get('stat') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ElixirActionNotify#stat")')
        self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('stat'),b)
        b.writeInt(o.get('type'))

    def write_ru_bdirect_overkings_cmd_itemizer_GetBankStateCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_GetBankStateReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('state') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetBankStateReply#state")')
        self.write_ru_bdirect_overkings_dto_bank_BankState(o.get('state'),b)

    def write_ru_bdirect_overkings_cmd_itemizer_ItemsGainNotify(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('corpseId')):
            raise ValueError('new SerialException("Non-null constraint violation: ItemsGainNotify#corpseId")')
        b.writeLong(o.get('corpseId'))
        if o.get('items') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemsGainNotify#items")')
        b.writeInt(len(o.get('items') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('items') or []):
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('items')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_itemizer_MoveItemsCommand(self, o, b):
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveItemsCommand#bagId")')
        b.writeLong(o.get('bagId'))
        if isnan_(o.get('bagOrder')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeByte(o.get('bagOrder'))
        b.writeInt(o.get('count'))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveItemsCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if o.get('source') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MoveItemsCommand#source")')
        b.writeInt(eid(o.get('source')))
        if o.get('target') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MoveItemsCommand#target")')
        b.writeInt(eid(o.get('target')))

    def write_ru_bdirect_overkings_cmd_itemizer_MoveItemsFromMailCommand(self, o, b):
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveItemsFromMailCommand#bagId")')
        b.writeLong(o.get('bagId'))
        if isnan_(o.get('bagOrder')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeByte(o.get('bagOrder'))
        b.writeInt(o.get('count'))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveItemsFromMailCommand#itemId")')
        b.writeLong(o.get('itemId'))
        if isnan_(o.get('messageId')):
            raise ValueError('new SerialException("Non-null constraint violation: MoveItemsFromMailCommand#messageId")')
        b.writeLong(o.get('messageId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_PreresolveNotify(self, o, b):
        _loc3_ = 0
        if not o.get('itemSetGroups'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemSetGroups') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemSetGroups') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemSetGroup(o.get('itemSetGroups')[_loc3_],b)
                _loc3_ += 1
        if not o.get('itemSets'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemSets') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemSets') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemSet(o.get('itemSets')[_loc3_],b)
                _loc3_ += 1
        if not o.get('prototypes'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('prototypes') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('prototypes') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemPrototype(o.get('prototypes')[_loc3_],b)
                _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_itemizer_ResolveItemCommand(self, o, b):
        b.writeByte((1 if o.get('bank') else 0))
        b.writeLong(o.get('containerId'))
        b.writeInt(o.get('order'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ResolveItemPrototypeCommand(self, o, b):
        _loc3_ = 0
        if o.get('prototypes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResolveItemPrototypeCommand#prototypes")')
        b.writeInt(len(o.get('prototypes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('prototypes') or []):
            b.writeLong(o.get('prototypes')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ResolveItemPrototypeReply(self, o, b):
        _loc3_ = 0
        if o.get('prototypes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResolveItemPrototypeReply#prototypes")')
        b.writeInt(len(o.get('prototypes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('prototypes') or []):
            self.write_ru_bdirect_overkings_dto_items_ItemPrototype(o.get('prototypes')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ResolveItemReply(self, o, b):
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResolveItemReply#item")')
        self.write_ru_bdirect_overkings_dto_items_BaggedItem(o.get('item'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetCommand(self, o, b):
        _loc3_ = 0
        if o.get('itemSets') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResolveItemSetCommand#itemSets")')
        b.writeInt(len(o.get('itemSets') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('itemSets') or []):
            b.writeLong(o.get('itemSets')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetForGroupCommand(self, o, b):
        _loc3_ = 0
        if o.get('charClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResolveItemSetForGroupCommand#charClass")')
        b.writeInt(eid(o.get('charClass')))
        if o.get('itemGroupIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResolveItemSetForGroupCommand#itemGroupIds")')
        b.writeInt(len(o.get('itemGroupIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('itemGroupIds') or []):
            b.writeLong(o.get('itemGroupIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ResolveItemSetReply(self, o, b):
        _loc3_ = 0
        if o.get('itemSets') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResolveItemSetReply#itemSets")')
        b.writeInt(len(o.get('itemSets') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('itemSets') or []):
            self.write_ru_bdirect_overkings_dto_items_ItemSet(o.get('itemSets')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ResolveResourceImageCommand(self, o, b):
        _loc3_ = 0
        if o.get('images') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResolveResourceImageCommand#images")')
        b.writeInt(len(o.get('images') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('images') or []):
            b.writeString(o.get('images')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ResolveResourceImageReply(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('replyOn'))
        if o.get('resources') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResolveResourceImageReply#resources")')
        b.writeInt(len(o.get('resources') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('resources') or []):
            self.write_ru_bdirect_overkings_cmd_itemizer_ResourceImageData(o.get('resources')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_itemizer_ResourceImageData(self, o, b):
        if o.get('data') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourceImageData#data")')
        self.writeByteArray(o.get('data'),b)

    def write_ru_bdirect_overkings_cmd_itemizer_SharpenItemCommand(self, o, b):
        b.writeByte((1 if o.get('bonusSharpener') else 0))
        b.writeInt(o.get('count'))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: SharpenItemCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('sharpenerPrototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: SharpenItemCommand#sharpenerPrototypeId")')
        b.writeLong(o.get('sharpenerPrototypeId'))

    def write_ru_bdirect_overkings_cmd_mail_DeleteMessageCommand(self, o, b):
        if isnan_(o.get('messageId')):
            raise ValueError('new SerialException("Non-null constraint violation: DeleteMessageCommand#messageId")')
        b.writeLong(o.get('messageId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_mail_GetMailMessagePriceCommand(self, o, b):
        _loc3_ = 0
        b.writeByte((1 if o.get('instantDelivery') else 0))
        if not o.get('itemIds'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemIds') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemIds') or []):
                b.writeLong(o.get('itemIds')[_loc3_])
                _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_mail_GetMailMessagePriceReply(self, o, b):
        b.writeLong(o.get('price'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_mail_GetMailMessagesCommand(self, o, b):
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_mail_GetMailMessagesReply(self, o, b):
        _loc3_ = 0
        if o.get('messages') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetMailMessagesReply#messages")')
        b.writeInt(len(o.get('messages') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('messages') or []):
            self.write_ru_bdirect_overkings_dto_mail_MailMessageLite(o.get('messages')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_cmd_mail_GetMoneyFromMailCommand(self, o, b):
        if isnan_(o.get('messageId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetMoneyFromMailCommand#messageId")')
        b.writeLong(o.get('messageId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_mail_MailMessageExpiredNotify(self, o, b):
        if isnan_(o.get('messageId')):
            raise ValueError('new SerialException("Non-null constraint violation: MailMessageExpiredNotify#messageId")')
        b.writeLong(o.get('messageId'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_mail_NewMailMessageNotify(self, o, b):
        if o.get('message') == None:
            raise ValueError('new SerialException("Non-null constraint violation: NewMailMessageNotify#message")')
        self.write_ru_bdirect_overkings_dto_mail_MailMessageLite(o.get('message'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_mail_ReadMessageCommand(self, o, b):
        if isnan_(o.get('messageId')):
            raise ValueError('new SerialException("Non-null constraint violation: ReadMessageCommand#messageId")')
        b.writeLong(o.get('messageId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_mail_ReadMessageReply(self, o, b):
        if not o.get('message'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_mail_MailMessage(o.get('message'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_mail_ReturnMailMessageCommand(self, o, b):
        if isnan_(o.get('messageId')):
            raise ValueError('new SerialException("Non-null constraint violation: ReturnMailMessageCommand#messageId")')
        b.writeLong(o.get('messageId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_mail_SendMailMessageCommand(self, o, b):
        _loc3_ = 0
        if o.get('body') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SendMailMessageCommand#body")')
        b.writeString(o.get('body'))
        if o.get('destCharName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SendMailMessageCommand#destCharName")')
        b.writeString(o.get('destCharName'))
        b.writeByte((1 if o.get('instantDelivery') else 0))
        if not o.get('itemIds'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemIds') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemIds') or []):
                b.writeLong(o.get('itemIds')[_loc3_])
                _loc3_ += 1
        b.writeLong(o.get('money'))
        b.writeInt(o.get('seqId'))
        if o.get('subject') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SendMailMessageCommand#subject")')
        b.writeString(o.get('subject'))

    def write_ru_bdirect_overkings_cmd_mail_SendMailMessageReply(self, o, b):
        b.writeLong(o.get('deliveryTime'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_platinum_BuyPremiumAccountCommand(self, o, b):
        if o.get('duration') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BuyPremiumAccountCommand#duration")')
        b.writeInt(eid(o.get('duration')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_platinum_ConvertPlatinumCommand(self, o, b):
        b.writeInt(o.get('amount'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_platinum_GetCopperByPlatinumCommand(self, o, b):
        b.writeLong(o.get('platinum'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_platinum_GetCopperByPlatinumReply(self, o, b):
        b.writeLong(o.get('money'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_platinum_GetPlatinumByCopperCommand(self, o, b):
        b.writeLong(o.get('money'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_platinum_GetPlatinumByCopperReply(self, o, b):
        b.writeLong(o.get('platinum'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_platinum_GetPlatinumStateCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_platinum_PlatinumAddedNotify(self, o, b):
        b.writeInt(o.get('amount'))
        b.writeInt(o.get('balanceDelta'))

    def write_ru_bdirect_overkings_cmd_platinum_PlatinumOnNextPayNotify(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_platinum_PlatinumOperationReply(self, o, b):
        b.writeByte((1 if o.get('discountsEnabled') else 0))
        b.writeLong(o.get('platinumBalance'))
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('replyTimestamp'))
        b.writeInt(o.get('seqId'))
        b.writeByte((1 if o.get('success') else 0))

    def write_ru_bdirect_overkings_cmd_platinum_PlatinumStateReply(self, o, b):
        b.writeByte((1 if o.get('discountsEnabled') else 0))
        b.writeLong(o.get('platinumBalance'))
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('replyTimestamp'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_platinum_PremiumAccountTimeChangedNotify(self, o, b):
        b.writeLong(o.get('premiumAccountTimeLeft'))

    def write_ru_bdirect_overkings_cmd_proposals_ProposalOperationCommand(self, o, b):
        if isnan_(o.get('proposalId')):
            raise ValueError('new SerialException("Non-null constraint violation: ProposalOperationCommand#proposalId")')
        b.writeLong(o.get('proposalId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_proposals_ProposalResponseCommand(self, o, b):
        if isnan_(o.get('proposalId')):
            raise ValueError('new SerialException("Non-null constraint violation: ProposalResponseCommand#proposalId")')
        b.writeLong(o.get('proposalId'))
        b.writeInt(o.get('seqId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProposalResponseCommand#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_proposals_ProposalSentReply(self, o, b):
        b.writeLong(o.get('proposalId'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_proposals_WithdrawProposalCommand(self, o, b):
        b.writeLong(o.get('charId'))
        b.writeLong(o.get('proposalId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_proposals_WithdrawProposalNotify(self, o, b):
        b.writeLong(o.get('proposalId'))

    def write_ru_bdirect_overkings_cmd_pvp_AbstractAttackCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetCharId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractAttackCommand#targetCharId")')
        b.writeLong(o.get('targetCharId'))

    def write_ru_bdirect_overkings_cmd_pvp_ActiveServiceChangedNotify(self, o, b):
        if not o.get('serviceInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_services_ServiceInfo(o.get('serviceInfo'),b)

    def write_ru_bdirect_overkings_cmd_pvp_AmbushCanceledNotify(self, o, b):
        _loc3_ = 0
        if o.get('targetCharNames') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AmbushCanceledNotify#targetCharNames")')
        b.writeInt(len(o.get('targetCharNames') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('targetCharNames') or []):
            b.writeString(o.get('targetCharNames')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_pvp_AmbushCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetCharId')):
            raise ValueError('new SerialException("Non-null constraint violation: AmbushCommand#targetCharId")')
        b.writeLong(o.get('targetCharId'))

    def write_ru_bdirect_overkings_cmd_pvp_AmbushFailedNotify(self, o, b):
        b.writeByte((1 if o.get('byOtherAmbush') else 0))
        if o.get('targetCharName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AmbushFailedNotify#targetCharName")')
        b.writeString(o.get('targetCharName'))

    def write_ru_bdirect_overkings_cmd_pvp_AmbushMangerNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: AmbushMangerNotify#charId")')
        b.writeLong(o.get('charId'))
        if o.get('charName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AmbushMangerNotify#charName")')
        b.writeString(o.get('charName'))
        b.writeByte((1 if o.get('showMessage') else 0))
        b.writeByte((1 if o.get('showPopup') else 0))

    def write_ru_bdirect_overkings_cmd_pvp_AttackCommand(self, o, b):
        if isnan_(o.get('offerId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('offerId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetCharId')):
            raise ValueError('new SerialException("Non-null constraint violation: AttackCommand#targetCharId")')
        b.writeLong(o.get('targetCharId'))

    def write_ru_bdirect_overkings_cmd_pvp_AttackNotify(self, o, b):
        if o.get('attackerId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackNotify#attackerId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('attackerId'),b)
        if o.get('attackerName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackNotify#attackerName")')
        b.writeString(o.get('attackerName'))
        if not o.get('defendLevelChange'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto(o.get('defendLevelChange'),b)
        if o.get('defenderId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackNotify#defenderId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('defenderId'),b)
        if o.get('defenderName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackNotify#defenderName")')
        b.writeString(o.get('defenderName'))
        if o.get('popupKind') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackNotify#popupKind")')
        b.writeInt(eid(o.get('popupKind')))
        b.writeByte((1 if o.get('showMessage') else 0))

    def write_ru_bdirect_overkings_cmd_pvp_AttackOfferLimitNotify(self, o, b):
        b.writeLong(o.get('timeout'))

    def write_ru_bdirect_overkings_cmd_pvp_AttackOfferNotify(self, o, b):
        b.writeLong(o.get('decisionTime'))
        if o.get('defenderName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackOfferNotify#defenderName")')
        b.writeString(o.get('defenderName'))
        b.writeInt(o.get('defenderPower'))
        if o.get('offerDto') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackOfferNotify#offerDto")')
        self.write_ru_bdirect_overkings_dto_pvp_AttackOfferDto(o.get('offerDto'),b)

    def write_ru_bdirect_overkings_cmd_pvp_AttackableCharactersChangesNotify(self, o, b):
        _loc3_ = 0
        if o.get('changed') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackableCharactersChangesNotify#changed")')
        b.writeInt(len(o.get('changed') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('changed') or []):
            self.write_ru_bdirect_overkings_dto_pvp_AttackableCharacterDto(o.get('changed')[_loc3_],b)
            _loc3_ += 1
        if o.get('removed') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackableCharactersChangesNotify#removed")')
        b.writeInt(len(o.get('removed') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('removed') or []):
            b.writeLong(o.get('removed')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_pvp_CancelAmbushCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: CancelAmbushCommand#charId")')
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_pvp_CancelAttackOfferCommand(self, o, b):
        if isnan_(o.get('offerId')):
            raise ValueError('new SerialException("Non-null constraint violation: CancelAttackOfferCommand#offerId")')
        b.writeLong(o.get('offerId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_pvp_IntendAmbushCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetCharId')):
            raise ValueError('new SerialException("Non-null constraint violation: IntendAmbushCommand#targetCharId")')
        b.writeLong(o.get('targetCharId'))

    def write_ru_bdirect_overkings_cmd_pvp_IntendAmbushReply(self, o, b):
        if not o.get('defendLevelChange'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto(o.get('defendLevelChange'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_pvp_IntendAttackCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetCharId')):
            raise ValueError('new SerialException("Non-null constraint violation: IntendAttackCommand#targetCharId")')
        b.writeLong(o.get('targetCharId'))

    def write_ru_bdirect_overkings_cmd_pvp_IntendAttackReply(self, o, b):
        if not o.get('defendLevelChange'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto(o.get('defendLevelChange'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_pvp_PullOutCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetCharId')):
            raise ValueError('new SerialException("Non-null constraint violation: PullOutCommand#targetCharId")')
        b.writeLong(o.get('targetCharId'))

    def write_ru_bdirect_overkings_cmd_pvp_RatingDecreaseStartedNotify(self, o, b):
        b.writeByte((1 if o.get('offlineChange') else 0))

    def write_ru_bdirect_overkings_cmd_pvp_RatingRenewedNotify(self, o, b):
        b.writeInt(o.get('rank'))
        b.writeDouble(o.get('rating'))

    def write_ru_bdirect_overkings_cmd_pvp_RemoveOfferNotify(self, o, b):
        if isnan_(o.get('offerId')):
            raise ValueError('new SerialException("Non-null constraint violation: RemoveOfferNotify#offerId")')
        b.writeLong(o.get('offerId'))

    def write_ru_bdirect_overkings_cmd_pvp_TargetedOfferNotify(self, o, b):
        b.writeLong(o.get('decisionTime'))
        if isnan_(o.get('offerId')):
            raise ValueError('new SerialException("Non-null constraint violation: TargetedOfferNotify#offerId")')
        b.writeLong(o.get('offerId'))

    def write_ru_bdirect_overkings_cmd_quests_AbandonQuestCommand(self, o, b):
        b.writeLong(o.get('prototypeId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_quests_AcceptQuestCommand(self, o, b):
        b.writeLong(o.get('prototypeId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_quests_GetInProgressQuestsCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_quests_GetNPCQuestsListCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_quests_QuestsListReply(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('activeQuests'))
        b.writeByte((1 if o.get('hasActiveQuests') else 0))
        b.writeByte((1 if o.get('hasQuestsForLaterLevel') else 0))
        b.writeInt(o.get('maxQuests'))
        if o.get('quests') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestsListReply#quests")')
        b.writeInt(len(o.get('quests') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('quests') or []):
            self.write_ru_bdirect_overkings_dto_quests_QuestsListItem(o.get('quests')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_quests_TurnInQuestCommand(self, o, b):
        b.writeLong(o.get('prototypeId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_quickpanel_QuickPanelChangedNotify(self, o, b):
        if o.get('config') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuickPanelChangedNotify#config")')
        self.write_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig(o.get('config'),b)

    def write_ru_bdirect_overkings_cmd_quickpanel_SetAutoAbilityIndexCommand(self, o, b):
        b.writeInt(o.get('autoAbilityIndex'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_quickpanel_SetBottlesAutoUseCommand(self, o, b):
        b.writeByte((1 if o.get('on') else 0))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_quickpanel_SetBottlesAutoUseNotify(self, o, b):
        b.writeByte((1 if o.get('on') else 0))

    def write_ru_bdirect_overkings_cmd_quickpanel_SetQuickPanelCommand(self, o, b):
        if o.get('config') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SetQuickPanelCommand#config")')
        self.write_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig(o.get('config'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_ratings_AchieveRatingsQueryReply(self, o, b):
        _loc3_ = 0
        if o.get('entries') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AchieveRatingsQueryReply#entries")')
        b.writeInt(len(o.get('entries') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('entries') or []):
            self.write_ru_bdirect_overkings_dto_ratings_CharacterAchieveRatingEntry(o.get('entries')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('ownStanding')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('ownStanding'))
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_cmd_ratings_ArenaRatingsQueryReply(self, o, b):
        _loc3_ = 0
        if o.get('entries') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ArenaRatingsQueryReply#entries")')
        b.writeInt(len(o.get('entries') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('entries') or []):
            self.write_ru_bdirect_overkings_dto_ratings_ArenaRatingEntry(o.get('entries')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('ownStanding')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('ownStanding'))
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('seasonTimeLeft'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_cmd_ratings_CharacterPvPRatingsQueryReply(self, o, b):
        _loc3_ = 0
        if o.get('entries') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPvPRatingsQueryReply#entries")')
        b.writeInt(len(o.get('entries') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('entries') or []):
            self.write_ru_bdirect_overkings_dto_ratings_CharacterPvPRatingEntry(o.get('entries')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('ownStanding')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('ownStanding'))
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('seasonTimeLeft'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_cmd_ratings_ClanAchieveRatingsQueryReply(self, o, b):
        _loc3_ = 0
        if o.get('entries') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanAchieveRatingsQueryReply#entries")')
        b.writeInt(len(o.get('entries') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('entries') or []):
            self.write_ru_bdirect_overkings_dto_ratings_ClanRatingEntry(o.get('entries')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('ownStanding')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('ownStanding'))
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('seasonTimeLeft'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_cmd_ratings_RatingsQueryCommand(self, o, b):
        b.writeInt(o.get('pageId'))
        if o.get('query') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RatingsQueryCommand#query")')
        self.write_ru_bdirect_overkings_dto_ratings_RatingQuery(o.get('query'),b)
        b.writeInt(o.get('seqId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RatingsQueryCommand#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_ratings_RatingsQueryReply(self, o, b):
        if isnan_(o.get('ownStanding')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('ownStanding'))
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_cmd_ratings_TournamentRatingQueryReply(self, o, b):
        _loc3_ = 0
        if o.get('entries') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRatingQueryReply#entries")')
        b.writeInt(len(o.get('entries') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('entries') or []):
            self.write_ru_bdirect_overkings_dto_ratings_CharacterTournamentRatingEntry(o.get('entries')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('ownStanding')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('ownStanding'))
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_cmd_relations_AddRelationCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: AddRelationCommand#charId")')
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AddRelationCommand#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_relations_RelatedCharacterDeletedNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: RelatedCharacterDeletedNotify#charId")')
        b.writeLong(o.get('charId'))

    def write_ru_bdirect_overkings_cmd_relations_RelatedCharacterInfoChangedNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: RelatedCharacterInfoChangedNotify#charId")')
        b.writeLong(o.get('charId'))
        if o.get('info') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RelatedCharacterInfoChangedNotify#info")')
        self.write_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo(o.get('info'),b)

    def write_ru_bdirect_overkings_cmd_relations_RelatedCharacterWentOfflineNotify(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: RelatedCharacterWentOfflineNotify#charId")')
        b.writeLong(o.get('charId'))

    def write_ru_bdirect_overkings_cmd_relations_RemoveRelationCommand(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: RemoveRelationCommand#charId")')
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RemoveRelationCommand#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_services_ClientTopNotify(self, o, b):
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClientTopNotify#type")')
        b.writeInt(eid(o.get('type')))
        b.writeDouble(o.get('value'))

    def write_ru_bdirect_overkings_cmd_shop_AbstractBuyCommand(self, o, b):
        b.writeByte((1 if o.get('allowPlatinumPart') else 0))
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractBuyCommand#bagId")')
        b.writeLong(o.get('bagId'))
        if isnan_(o.get('bagOrder')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('bagOrder'))
        b.writeInt(o.get('count'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('slotId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractBuyCommand#slotId")')
        b.writeInt(o.get('slotId'))

    def write_ru_bdirect_overkings_cmd_shop_BuyItemCommand(self, o, b):
        b.writeByte((1 if o.get('allowPlatinumPart') else 0))
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: BuyItemCommand#bagId")')
        b.writeLong(o.get('bagId'))
        if isnan_(o.get('bagOrder')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('bagOrder'))
        b.writeInt(o.get('count'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('slotId')):
            raise ValueError('new SerialException("Non-null constraint violation: BuyItemCommand#slotId")')
        b.writeInt(o.get('slotId'))

    def write_ru_bdirect_overkings_cmd_shop_BuyItemGlobalCommand(self, o, b):
        b.writeByte((1 if o.get('allowPlatinumPart') else 0))
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: BuyItemGlobalCommand#bagId")')
        b.writeLong(o.get('bagId'))
        if isnan_(o.get('bagOrder')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('bagOrder'))
        b.writeInt(o.get('count'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('slotId')):
            raise ValueError('new SerialException("Non-null constraint violation: BuyItemGlobalCommand#slotId")')
        b.writeInt(o.get('slotId'))

    def write_ru_bdirect_overkings_cmd_shop_BuybackItemCommand(self, o, b):
        if isnan_(o.get('bagId')):
            raise ValueError('new SerialException("Non-null constraint violation: BuybackItemCommand#bagId")')
        b.writeLong(o.get('bagId'))
        if isnan_(o.get('bagOrder')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('bagOrder'))
        b.writeInt(o.get('order'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_shop_BuybackItemReply(self, o, b):
        _loc3_ = 0
        if o.get('buyback') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BuybackItemReply#buyback")')
        b.writeInt(len(o.get('buyback') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('buyback') or []):
            self.write_ru_bdirect_overkings_dto_shop_BuyBackSlotDto(o.get('buyback')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_shop_GetRepairAllPriceCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_shop_GetRepairPriceCommand(self, o, b):
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_shop_GetRepairPriceReply(self, o, b):
        b.writeLong(o.get('price'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_shop_GetShopStateCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeByte((1 if o.get('suitableOnly') else 0))

    def write_ru_bdirect_overkings_cmd_shop_GetShopStateGlobalCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeByte((1 if o.get('suitableOnly') else 0))

    def write_ru_bdirect_overkings_cmd_shop_GetShopStateGlobalReply(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('sets') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetShopStateGlobalReply#sets")')
        b.writeInt(len(o.get('sets') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('sets') or []):
            self.write_ru_bdirect_overkings_dto_shop_ShopSlotsSet(o.get('sets')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_shop_GetShopStateReply(self, o, b):
        _loc3_ = 0
        if o.get('buyback') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetShopStateReply#buyback")')
        b.writeInt(len(o.get('buyback') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('buyback') or []):
            self.write_ru_bdirect_overkings_dto_shop_BuyBackSlotDto(o.get('buyback')[_loc3_],b)
            _loc3_ += 1
        b.writeByte((1 if o.get('categoryFilter') else 0))
        if o.get('price') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetShopStateReply#price")')
        self.writeMap(o.get('price'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('sets') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetShopStateReply#sets")')
        b.writeInt(len(o.get('sets') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('sets') or []):
            self.write_ru_bdirect_overkings_dto_shop_ShopSlotsSet(o.get('sets')[_loc3_],b)
            _loc3_ += 1
        if o.get('shopKind') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetShopStateReply#shopKind")')
        b.writeInt(eid(o.get('shopKind')))

    def write_ru_bdirect_overkings_cmd_shop_RepairAllCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_shop_RepairCommand(self, o, b):
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_shop_SellItemCommand(self, o, b):
        b.writeInt(o.get('count'))
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_shop_SellItemReply(self, o, b):
        _loc3_ = 0
        if o.get('buyback') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SellItemReply#buyback")')
        b.writeInt(len(o.get('buyback') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('buyback') or []):
            self.write_ru_bdirect_overkings_dto_shop_BuyBackSlotDto(o.get('buyback')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_social_AttachCharacterToSocialCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_social_DetachCharacterFromSocialCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_social_LinkAccountToSocialCommand(self, o, b):
        if isnan_(o.get('birthday')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('birthday'))
        if not o.get('city'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('city'))
        if not o.get('firstName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('firstName'))
        if not o.get('imageId'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('imageId'))
        b.writeInt(o.get('seqId'))
        if o.get('sex') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LinkAccountToSocialCommand#sex")')
        b.writeInt(eid(o.get('sex')))
        if o.get('socialId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LinkAccountToSocialCommand#socialId")')
        b.writeString(o.get('socialId'))

    def write_ru_bdirect_overkings_cmd_stats_AbstractStatsCommand(self, o, b):
        if o.get('authKey') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractStatsCommand#authKey")')
        self.writeByteArray(o.get('authKey'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_stats_ConfirmStatsDownloadCommand(self, o, b):
        _loc3_ = 0
        if o.get('authKey') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConfirmStatsDownloadCommand#authKey")')
        self.writeByteArray(o.get('authKey'),b)
        if o.get('ids') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConfirmStatsDownloadCommand#ids")')
        b.writeInt(len(o.get('ids') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('ids') or []):
            b.writeLong(o.get('ids')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('sequenceId'))
        if o.get('serverId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConfirmStatsDownloadCommand#serverId")')
        self.write_ru_bdirect_overkings_dto_b2b_ServerId(o.get('serverId'),b)

    def write_ru_bdirect_overkings_cmd_stats_ConfirmStatsDownloadReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('sequenceId'))

    def write_ru_bdirect_overkings_cmd_stats_GetStatsAuthTokenCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_stats_GetStatsAuthTokenReply(self, o, b):
        if o.get('authToken') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetStatsAuthTokenReply#authToken")')
        b.writeString(o.get('authToken'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeLong(o.get('timestamp'))

    def write_ru_bdirect_overkings_cmd_stats_GetStatsEntriesCommand(self, o, b):
        if o.get('authKey') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetStatsEntriesCommand#authKey")')
        self.writeByteArray(o.get('authKey'),b)
        b.writeInt(o.get('countLimit'))
        b.writeInt(o.get('seqId'))
        if o.get('serverId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetStatsEntriesCommand#serverId")')
        self.write_ru_bdirect_overkings_dto_b2b_ServerId(o.get('serverId'),b)
        b.writeInt(o.get('sizeLimit'))

    def write_ru_bdirect_overkings_cmd_stats_GetStatsEntriesReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('serializedEntries') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetStatsEntriesReply#serializedEntries")')
        self.writeByteArray(o.get('serializedEntries'),b)

    def write_ru_bdirect_overkings_cmd_statusauction_GetStatusAuctionStateCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_statusauction_GetStatusAuctionStateReply(self, o, b):
        b.writeLong(o.get('diamondBalance'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if not o.get('state'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_StatusAuctionState(o.get('state'),b)

    def write_ru_bdirect_overkings_cmd_statusauction_StatusAuctionBidCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeLong(o.get('value'))

    def write_ru_bdirect_overkings_cmd_statusauction_StatusAuctionStateChangedNotify(self, o, b):
        if o.get('state') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatusAuctionStateChangedNotify#state")')
        self.write_ru_bdirect_overkings_dto_StatusAuctionState(o.get('state'),b)

    def write_ru_bdirect_overkings_cmd_system_AbstractSaveConfigCommand(self, o, b):
        if o.get('data') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractSaveConfigCommand#data")')
        self.writeByteArray(o.get('data'),b)
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('typeId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractSaveConfigCommand#typeId")')
        b.writeInt(o.get('typeId'))

    def write_ru_bdirect_overkings_cmd_system_CaptchaCommand(self, o, b):
        b.writeInt(o.get('captchaLevel'))
        b.writeInt(o.get('seqId'))
        b.writeByte((1 if o.get('success') else 0))

    def write_ru_bdirect_overkings_cmd_system_ClientExceptionCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if o.get('text') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClientExceptionCommand#text")')
        b.writeString(o.get('text'))

    def write_ru_bdirect_overkings_cmd_system_EnterServiceCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if not o.get('serviceInstanceId'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_services_InstanceId(o.get('serviceInstanceId'),b)
        if o.get('targetServiceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterServiceCommand#targetServiceId")')
        self.write_lmbrd_core_ServiceId(o.get('targetServiceId'),b)

    def write_ru_bdirect_overkings_cmd_system_EnterServiceReply(self, o, b):
        if isnan_(o.get('captchaLevel')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('captchaLevel'))
        if not o.get('difficultyLevel'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('difficultyLevel')))
        b.writeInt(o.get('replyOn'))
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterServiceReply#result")')
        b.writeInt(eid(o.get('result')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_system_JoinPvPCommand(self, o, b):
        if isnan_(o.get('mateId')):
            raise ValueError('new SerialException("Non-null constraint violation: JoinPvPCommand#mateId")')
        b.writeLong(o.get('mateId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_system_LeaveServiceCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if o.get('serviceInstanceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LeaveServiceCommand#serviceInstanceId")')
        self.write_ru_bdirect_overkings_dto_services_ServiceInstanceId(o.get('serviceInstanceId'),b)

    def write_ru_bdirect_overkings_cmd_system_LoadConfigReply(self, o, b):
        if o.get('data') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LoadConfigReply#data")')
        self.writeByteArray(o.get('data'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_system_PingCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_system_SaveAccountConfigCommand(self, o, b):
        if o.get('data') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SaveAccountConfigCommand#data")')
        self.writeByteArray(o.get('data'),b)
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('typeId')):
            raise ValueError('new SerialException("Non-null constraint violation: SaveAccountConfigCommand#typeId")')
        b.writeInt(o.get('typeId'))

    def write_ru_bdirect_overkings_cmd_system_SaveCharConfigCommand(self, o, b):
        if o.get('data') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SaveCharConfigCommand#data")')
        self.writeByteArray(o.get('data'),b)
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('typeId')):
            raise ValueError('new SerialException("Non-null constraint violation: SaveCharConfigCommand#typeId")')
        b.writeInt(o.get('typeId'))

    def write_ru_bdirect_overkings_cmd_system_SaveConnectionInfoCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeLong(o.get('speed'))

    def write_ru_bdirect_overkings_cmd_system_ServiceDisconnectNotify(self, o, b):
        pass

    def write_ru_bdirect_overkings_cmd_system_ShutdownNotify(self, o, b):
        if not o.get('downtimeDuration'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('downtimeDuration'))
        b.writeLong(o.get('millisLeft'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))

    def write_ru_bdirect_overkings_cmd_tournament_GetOwnTournamentTeamCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetOwnTournamentTeamCommand#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentInfoCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetTournamentInfoCommand#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentInfoReply(self, o, b):
        if not o.get('info'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write(o.get('info'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentNameCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetTournamentNameCommand#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentNameReply(self, o, b):
        if not o.get('name'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingReply(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('replyOn'))
        if not o.get('result'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('result') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('result') or []):
                self.write_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfo(o.get('result')[_loc3_],b)
                _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingsCommand(self, o, b):
        _loc3_ = 0
        if o.get('charIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetTournamentRatingsCommand#charIds")')
        b.writeInt(len(o.get('charIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('charIds') or []):
            b.writeLong(o.get('charIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentRatingsReply(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('replyOn'))
        if not o.get('result'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('result') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('result') or []):
                self.write_ru_bdirect_overkings_cmd_charprofile_TournamentRatingInfos(o.get('result')[_loc3_],b)
                _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentRemindersCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentRemindersReply(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if not o.get('tournaments'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('tournaments') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('tournaments') or []):
                self.write_ru_bdirect_overkings_dto_tournament_TournamentReminder(o.get('tournaments')[_loc3_],b)
                _loc3_ += 1

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentRoundCommand(self, o, b):
        if isnan_(o.get('roundId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetTournamentRoundCommand#roundId")')
        b.writeInt(o.get('roundId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetTournamentRoundCommand#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentRoundReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        if not o.get('round'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_tournament_TournamentRound(o.get('round'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('teamId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetTournamentTeamCommand#teamId")')
        b.writeLong(o.get('teamId'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetTournamentTeamCommand#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamsCommand(self, o, b):
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetTournamentTeamsCommand#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentTeamsReply(self, o, b):
        if not o.get('page'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_tournament_team_TeamsPage(o.get('page'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentsListCommand(self, o, b):
        b.writeByte((1 if o.get('includeFinished') else 0))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_GetTournamentsListReply(self, o, b):
        if not o.get('list'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.writeList(o.get('list'),b)
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_tournament_LeaveTournamentCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: LeaveTournamentCommand#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_cmd_tournament_TournamentTeamReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if not o.get('team'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_tournament_team_TeamDto(o.get('team'),b)

    def write_ru_bdirect_overkings_cmd_trade_CancelTradeCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_trade_CancelTradeNotify(self, o, b):
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CancelTradeNotify#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_trade_CommitTradeOfferCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('version'))

    def write_ru_bdirect_overkings_cmd_trade_CommitTradeOfferNotify(self, o, b):
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CommitTradeOfferNotify#result")')
        b.writeInt(eid(o.get('result')))
        b.writeInt(o.get('version'))

    def write_ru_bdirect_overkings_cmd_trade_CommitTradeOfferReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CommitTradeOfferReply#result")')
        b.writeInt(eid(o.get('result')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        b.writeInt(o.get('version'))

    def write_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferNotify(self, o, b):
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PrepareTradeOfferNotify#result")')
        b.writeInt(eid(o.get('result')))
        b.writeInt(o.get('version'))

    def write_ru_bdirect_overkings_cmd_trade_PrepareTradeOfferReply(self, o, b):
        b.writeInt(o.get('replyOn'))
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PrepareTradeOfferReply#result")')
        b.writeInt(eid(o.get('result')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_trade_TradeInviteCommand(self, o, b):
        b.writeLong(o.get('charId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_trade_TradeInviteNotify(self, o, b):
        if o.get('initiatorName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TradeInviteNotify#initiatorName")')
        b.writeString(o.get('initiatorName'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if isnan_(o.get('proposalId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('proposalId'))
        b.writeLong(o.get('proposerId'))

    def write_ru_bdirect_overkings_cmd_trade_TradeInviteResponseCommand(self, o, b):
        if isnan_(o.get('proposalId')):
            raise ValueError('new SerialException("Non-null constraint violation: TradeInviteResponseCommand#proposalId")')
        b.writeLong(o.get('proposalId'))
        b.writeInt(o.get('seqId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TradeInviteResponseCommand#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_trade_TradeInviteResponseNotify(self, o, b):
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('partnerId'))
        if o.get('partnerName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TradeInviteResponseNotify#partnerName")')
        b.writeString(o.get('partnerName'))
        b.writeLong(o.get('respondedProposalId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TradeInviteResponseNotify#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_cmd_trade_TradePropositionsUpdatedNotify(self, o, b):
        if o.get('offer') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TradePropositionsUpdatedNotify#offer")')
        self.write_ru_bdirect_overkings_dto_trade_TradeProposition(o.get('offer'),b)
        b.writeByte((1 if o.get('partnerUpdate') else 0))
        if o.get('request') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TradePropositionsUpdatedNotify#request")')
        self.write_ru_bdirect_overkings_dto_trade_TradeProposition(o.get('request'),b)
        b.writeInt(o.get('version'))

    def write_ru_bdirect_overkings_cmd_trade_UpdateTradeOfferCommand(self, o, b):
        _loc3_ = 0
        if o.get('itemIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UpdateTradeOfferCommand#itemIds")')
        b.writeInt(len(o.get('itemIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('itemIds') or []):
            b.writeLong(o.get('itemIds')[_loc3_])
            _loc3_ += 1
        b.writeLong(o.get('money'))
        if o.get('positions') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UpdateTradeOfferCommand#positions")')
        b.writeInt(len(o.get('positions') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('positions') or []):
            b.writeInt(o.get('positions')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_ActivateDifficultyLevelCommand(self, o, b):
        if o.get('difficultyLevel') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ActivateDifficultyLevelCommand#difficultyLevel")')
        b.writeInt(eid(o.get('difficultyLevel')))
        b.writeInt(o.get('seqId'))
        if o.get('targetServiceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ActivateDifficultyLevelCommand#targetServiceId")')
        self.write_lmbrd_core_ServiceId(o.get('targetServiceId'),b)
        b.writeByte((1 if o.get('useBonus') else 0))

    def write_ru_bdirect_overkings_cmd_useitem_ActivatePremiumAccountCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: ActivatePremiumAccountCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_AddBonusCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: AddBonusCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: AddBonusCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_AddBonusCommandSuccessReply(self, o, b):
        b.writeByte((1 if o.get('maxBonusCountLimit') else 0))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        b.writeByte((1 if o.get('success') else 0))

    def write_ru_bdirect_overkings_cmd_useitem_AddToItemSetCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: AddToItemSetCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: AddToItemSetCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_ApplyClanEmblemCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: ApplyClanEmblemCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_AvoidPvPQuotaCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: AvoidPvPQuotaCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_CancelDeleteCharacterCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: CancelDeleteCharacterCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_CharmItemCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: CharmItemCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: CharmItemCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_ClanCreationCheckCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_ClanCreationCommand(self, o, b):
        if o.get('clanName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanCreationCommand#clanName")')
        b.writeString(o.get('clanName'))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanCreationCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_DefendLevelNullifyCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: DefendLevelNullifyCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_DeleteCharacterCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: DeleteCharacterCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_DeleteCharacterReply(self, o, b):
        b.writeLong(o.get('millisTillDelete'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_DowngradeItemSetCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: DowngradeItemSetCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: DowngradeItemSetCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_DrinkPotionByPrototypeCommand(self, o, b):
        b.writeInt(o.get('count'))
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: DrinkPotionByPrototypeCommand#prototypeId")')
        b.writeLong(o.get('prototypeId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_DrinkPotionCommand(self, o, b):
        b.writeInt(o.get('count'))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: DrinkPotionCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_GetRepairByKitPriceCommand(self, o, b):
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_GetRepairByKitPriceReply(self, o, b):
        b.writeInt(o.get('count'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_GetValidSetItemsCommand(self, o, b):
        if isnan_(o.get('itemPrototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: GetValidSetItemsCommand#itemPrototypeId")')
        b.writeLong(o.get('itemPrototypeId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_GetValidSetItemsReply(self, o, b):
        _loc3_ = 0
        if o.get('itemIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetValidSetItemsReply#itemIds")')
        b.writeInt(len(o.get('itemIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('itemIds') or []):
            b.writeLong(o.get('itemIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))
        if o.get('setName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GetValidSetItemsReply#setName")')
        b.writeString(o.get('setName'))

    def write_ru_bdirect_overkings_cmd_useitem_LearnRecipeCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: LearnRecipeCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_MutateSpectralItemCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: MutateSpectralItemCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: MutateSpectralItemCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_MutateToItemCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: MutateToItemCommand#itemId")')
        b.writeLong(o.get('itemId'))
        if isnan_(o.get('preferredContainerId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('preferredContainerId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_RemoveFromItemSetCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: RemoveFromItemSetCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: RemoveFromItemSetCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_RemoveNegativeBonusesCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: RemoveNegativeBonusesCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: RemoveNegativeBonusesCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_RenameCharacterCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: RenameCharacterCommand#itemId")')
        b.writeLong(o.get('itemId'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RenameCharacterCommand#name")')
        b.writeString(o.get('name'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_RenameCharacterReply(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RenameCharacterReply#name")')
        b.writeString(o.get('name'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_RenameClanCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: RenameClanCommand#itemId")')
        b.writeLong(o.get('itemId'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RenameClanCommand#name")')
        b.writeString(o.get('name'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_RenameClanReply(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RenameClanReply#name")')
        b.writeString(o.get('name'))
        b.writeInt(o.get('replyOn'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_RepairByKitCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: RepairByKitCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_ReplenishCraftPointsCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: ReplenishCraftPointsCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_ReplenishCraftPointsReply(self, o, b):
        b.writeInt(o.get('delta'))
        b.writeInt(o.get('replyOn'))
        b.writeLong(o.get('replyTimestamp'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_SendProfileGiftCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: SendProfileGiftCommand#itemId")')
        b.writeLong(o.get('itemId'))
        if o.get('message') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SendProfileGiftCommand#message")')
        b.writeString(o.get('message'))
        b.writeInt(o.get('seqId'))
        if o.get('targetCharName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SendProfileGiftCommand#targetCharName")')
        b.writeString(o.get('targetCharName'))
        if o.get('visibility') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SendProfileGiftCommand#visibility")')
        b.writeInt(eid(o.get('visibility')))

    def write_ru_bdirect_overkings_cmd_useitem_ShuffleBonusesCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: ShuffleBonusesCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: ShuffleBonusesCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_TeleportCharacterCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: TeleportCharacterCommand#itemId")')
        b.writeLong(o.get('itemId'))
        if isnan_(o.get('locationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('locationId'))
        b.writeInt(o.get('seqId'))
        if not o.get('serviceId'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('serviceId'))
        b.writeByte((1 if o.get('useRunicStone') else 0))

    def write_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusCatalystCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseAbilityBonusCatalystCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseAbilityBonusCatalystCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseAbilityBonusCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseAbilityBonusCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_UseAbilityBonusExtractorCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseAbilityBonusExtractorCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))
        if isnan_(o.get('targetItemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseAbilityBonusExtractorCommand#targetItemId")')
        b.writeLong(o.get('targetItemId'))

    def write_ru_bdirect_overkings_cmd_useitem_UseDampCleanerCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseDampCleanerCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_UseExperienceGrowthEnablerCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseExperienceGrowthEnablerCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_UseExperienceNullifierCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseExperienceNullifierCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_UseForStatusPointsCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseForStatusPointsCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_UseItemCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseItemCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_UseLotteryTicketCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UseLotteryTicketCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_UseLotteryTicketReply(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('replyOn'))
        if o.get('result') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UseLotteryTicketReply#result")')
        b.writeInt(len(o.get('result') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('result') or []):
            self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('result')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_useitem_UsePvpStaticticsNullifierCommand(self, o, b):
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: UsePvpStaticticsNullifierCommand#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_vkvotes_BuyPremiumAccountVkCommand(self, o, b):
        if o.get('duration') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BuyPremiumAccountVkCommand#duration")')
        b.writeInt(eid(o.get('duration')))
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_cmd_vkvotes_ConvertVkontakteVotesCommand(self, o, b):
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_dto_AbstractPage(self, o, b):
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_dto_ClientGameConstants(self, o, b):
        pass

    def write_ru_bdirect_overkings_dto_GlobalCharIdDto(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GlobalCharIdDto#charId")')
        b.writeLong(o.get('charId'))
        if o.get('clusterId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GlobalCharIdDto#clusterId")')
        b.writeByte(eid(o.get('clusterId')))

    def write_ru_bdirect_overkings_dto_SerialEdge(self, o, b):
        if o.get('p1') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SerialEdge#p1")')
        self.write_ru_bdirect_overkings_dto_SerialPoint(o.get('p1'),b)
        if o.get('p2') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SerialEdge#p2")')
        self.write_ru_bdirect_overkings_dto_SerialPoint(o.get('p2'),b)

    def write_ru_bdirect_overkings_dto_SerialPathNode(self, o, b):
        b.writeLong(o.get('t'))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_dto_SerialPoint(self, o, b):
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_dto_ServiceBanner(self, o, b):
        _loc3_ = 0
        if not o.get('activatedAccessible'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeByte((1 if o.get('activatedAccessible') else 0))
        if not o.get('activatedLevel'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('activatedLevel')))
        b.writeLong(o.get('castleBfUnlockTime'))
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        b.writeByte((1 if o.get('isCastleBattlefield') else 0))
        b.writeByte((1 if o.get('isLockedToSomeCastle') else 0))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBanner#name")')
        b.writeString(o.get('name'))
        if not o.get('npcStatus'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('npcStatus')))
        if not o.get('questIds'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('questIds') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('questIds') or []):
                b.writeLong(o.get('questIds')[_loc3_])
                _loc3_ += 1
        if isnan_(o.get('requiredQuestPrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('requiredQuestPrototypeId'))
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBanner#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)
        if not o.get('serviceKeys'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('serviceKeys') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('serviceKeys') or []):
                self.write_ru_bdirect_overkings_dto_advmap_ServiceKey(o.get('serviceKeys')[_loc3_],b)
                _loc3_ += 1
        if o.get('serviceType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBanner#serviceType")')
        b.writeInt(eid(o.get('serviceType')))
        if not o.get('specificDescription'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write(o.get('specificDescription'),b)
        b.writeInt(o.get('turnPoints'))

    def write_ru_bdirect_overkings_dto_ServiceBattlefieldBanner(self, o, b):
        _loc3_ = 0
        b.writeByte((1 if o.get('allowsChangeDifficultyLevel') else 0))
        if o.get('bosses') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBattlefieldBanner#bosses")')
        b.writeInt(len(o.get('bosses') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('bosses') or []):
            b.writeString(o.get('bosses')[_loc3_])
            _loc3_ += 1
        if o.get('difficultyLevel') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBattlefieldBanner#difficultyLevel")')
        b.writeInt(eid(o.get('difficultyLevel')))
        if not o.get('exhaustion'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('exhaustion')))
        b.writeInt(o.get('fabledUnlocks'))
        b.writeInt(o.get('godlikeUnlocks'))
        b.writeByte((1 if o.get('groupBattlefield') else 0))
        b.writeInt(o.get('legendaryUnlocks'))
        if o.get('locks') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBattlefieldBanner#locks")')
        b.writeInt(len(o.get('locks') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locks') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceLock(o.get('locks')[_loc3_],b)
            _loc3_ += 1
        if o.get('megabosses') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBattlefieldBanner#megabosses")')
        b.writeInt(len(o.get('megabosses') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('megabosses') or []):
            b.writeString(o.get('megabosses')[_loc3_])
            _loc3_ += 1
        if isnan_(o.get('minimalMonsterLevel')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('minimalMonsterLevel'))
        if isnan_(o.get('monsterPower')):
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBattlefieldBanner#monsterPower")')
        b.writeDouble(o.get('monsterPower'))
        if o.get('monsters') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBattlefieldBanner#monsters")')
        b.writeInt(len(o.get('monsters') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('monsters') or []):
            b.writeString(o.get('monsters')[_loc3_])
            _loc3_ += 1
        b.writeByte((1 if o.get('multiStage') else 0))
        if not o.get('passedDifficulty'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('passedDifficulty')))
        b.writeByte((1 if o.get('strictlySingle') else 0))

    def write_ru_bdirect_overkings_dto_StatusAuctionState(self, o, b):
        if o.get('currency') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatusAuctionState#currency")')
        b.writeInt(eid(o.get('currency')))
        if isnan_(o.get('currentBid')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('currentBid'))
        b.writeByte((1 if o.get('isHighestBidder') else 0))
        b.writeByte((1 if o.get('isHighestBidderInClan') else 0))
        b.writeLong(o.get('millisLeft'))
        b.writeLong(o.get('minimalBid'))

    def write_ru_bdirect_overkings_dto_account_AuthSessionResult(self, o, b):
        if not o.get('battlefieldContentInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldContentInfo(o.get('battlefieldContentInfo'),b)
        b.writeByte((1 if o.get('success') else 0))

    def write_ru_bdirect_overkings_dto_account_AuthTrialSessionResult(self, o, b):
        if o.get('battlefieldContentInfo') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuthTrialSessionResult#battlefieldContentInfo")')
        self.write_ru_bdirect_overkings_dto_battlefield_BattlefieldContentInfo(o.get('battlefieldContentInfo'),b)
        if o.get('quickPanelConfig') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuthTrialSessionResult#quickPanelConfig")')
        self.write_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig(o.get('quickPanelConfig'),b)

    def write_ru_bdirect_overkings_dto_admin_DampAction(self, o, b):
        if o.get('channelType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DampAction#channelType")')
        b.writeInt(eid(o.get('channelType')))
        if not o.get('customLevel'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('customLevel')))
        b.writeByte((1 if o.get('deleteMessages') else 0))
        if o.get('reason') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DampAction#reason")')
        b.writeInt(eid(o.get('reason')))
        b.writeByte((1 if o.get('recommendBan') else 0))

    def write_ru_bdirect_overkings_dto_advmap_AdvMap(self, o, b):
        _loc3_ = 0
        if o.get('description') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AdvMap#description")')
        b.writeString(o.get('description'))
        b.writeInt(o.get('mapId'))
        b.writeInt(o.get('maxLevel'))
        b.writeInt(o.get('minLevel'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AdvMap#name")')
        b.writeString(o.get('name'))
        if o.get('servicePoints') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AdvMap#servicePoints")')
        b.writeInt(len(o.get('servicePoints') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePoints') or []):
            self.write_ru_bdirect_overkings_dto_advmap_ServicePointRef(o.get('servicePoints')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_advmap_AdvMapEdge(self, o, b):
        b.writeInt(o.get('destId'))
        b.writeInt(o.get('id'))
        b.writeInt(o.get('srcId'))

    def write_ru_bdirect_overkings_dto_advmap_AdvMapNode(self, o, b):
        b.writeInt(o.get('id'))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_dto_advmap_AdvMapPortalInfo(self, o, b):
        if isnan_(o.get('destinationMapId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('destinationMapId'))
        if o.get('portalType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AdvMapPortalInfo#portalType")')
        b.writeInt(eid(o.get('portalType')))

    def write_ru_bdirect_overkings_dto_advmap_AdvMapServicePoint(self, o, b):
        _loc3_ = 0
        if o.get('id') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AdvMapServicePoint#id")')
        b.writeString(o.get('id'))
        if o.get('nodes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AdvMapServicePoint#nodes")')
        b.writeInt(len(o.get('nodes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('nodes') or []):
            b.writeInt(o.get('nodes')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_advmap_AdvMapServicePointInfo(self, o, b):
        b.writeInt(o.get('locationId'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AdvMapServicePointInfo#name")')
        b.writeString(o.get('name'))
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AdvMapServicePointInfo#serviceId")')
        b.writeString(o.get('serviceId'))

    def write_ru_bdirect_overkings_dto_advmap_CastleStateDto(self, o, b):
        if not o.get('besiegingClanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('besiegingClanInfo'),b)
        b.writeByte((1 if o.get('isHighestBidder') else 0))
        b.writeLong(o.get('millisTillStatusChange'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleStateDto#name")')
        b.writeString(o.get('name'))
        if not o.get('ownerClanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('ownerClanInfo'),b)
        if not o.get('resourcePoint'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_advmap_ResourcePointStateDto(o.get('resourcePoint'),b)
        if o.get('status') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleStateDto#status")')
        b.writeInt(eid(o.get('status')))

    def write_ru_bdirect_overkings_dto_advmap_LocationInfo(self, o, b):
        b.writeInt(o.get('mapId'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LocationInfo#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_advmap_PathEdgeRef(self, o, b):
        b.writeInt(o.get('id'))
        b.writeInt(o.get('nodeDestRef'))
        b.writeInt(o.get('nodeSrcRef'))

    def write_ru_bdirect_overkings_dto_advmap_ResourcePointStateDto(self, o, b):
        b.writeByte((1 if o.get('captured') else 0))
        if o.get('kind') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointStateDto#kind")')
        b.writeInt(eid(o.get('kind')))
        if isnan_(o.get('millisTillStatusChange')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('millisTillStatusChange'))
        if isnan_(o.get('pillagerCharId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('pillagerCharId'))
        if not o.get('pillagerCharName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('pillagerCharName'))
        if o.get('status') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointStateDto#status")')
        b.writeInt(eid(o.get('status')))

    def write_ru_bdirect_overkings_dto_advmap_ServiceKey(self, o, b):
        if isnan_(o.get('itemPrototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: ServiceKey#itemPrototypeId")')
        b.writeLong(o.get('itemPrototypeId'))
        b.writeInt(o.get('quantity'))

    def write_ru_bdirect_overkings_dto_advmap_ServicePointRef(self, o, b):
        _loc3_ = 0
        b.writeByte((1 if o.get('enabled') else 0))
        b.writeInt(o.get('enterNode'))
        if o.get('id') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServicePointRef#id")')
        b.writeString(o.get('id'))
        if o.get('nodes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServicePointRef#nodes")')
        b.writeInt(len(o.get('nodes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('nodes') or []):
            b.writeInt(o.get('nodes')[_loc3_])
            _loc3_ += 1
        if o.get('serviceTypes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServicePointRef#serviceTypes")')
        b.writeInt(len(o.get('serviceTypes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('serviceTypes') or []):
            b.writeInt(eid(o.get('serviceTypes')[_loc3_]))
            _loc3_ += 1
        b.writeByte((1 if o.get('teleportable') else 0))

    def write_ru_bdirect_overkings_dto_arena_JoinSkirmishResult(self, o, b):
        if not o.get('error'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('error')))

    def write_ru_bdirect_overkings_dto_arena_SkirmishAchieveDto(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishAchieveDto#name")')
        b.writeInt(eid(o.get('name')))
        b.writeInt(o.get('value'))

    def write_ru_bdirect_overkings_dto_arena_SkirmishInfo(self, o, b):
        _loc3_ = 0
        if o.get('id') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishInfo#id")')
        self.write_ru_bdirect_overkings_dto_services_InstanceId(o.get('id'),b)
        if o.get('participants') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishInfo#participants")')
        b.writeInt(len(o.get('participants') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('participants') or []):
            self.write_ru_bdirect_overkings_dto_arena_SkirmishParticipantDto(o.get('participants')[_loc3_],b)
            _loc3_ += 1
        if o.get('state') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishInfo#state")')
        self.write_ru_bdirect_overkings_dto_arena_SkirmishStateDto(o.get('state'),b)

    def write_ru_bdirect_overkings_dto_arena_SkirmishParticipantDto(self, o, b):
        _loc3_ = 0
        if o.get('charClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishParticipantDto#charClass")')
        b.writeInt(eid(o.get('charClass')))
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishParticipantDto#charId")')
        b.writeLong(o.get('charId'))
        if not o.get('clanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('clanInfo'),b)
        b.writeInt(o.get('deathCount'))
        if o.get('initialRating') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishParticipantDto#initialRating")')
        self.write_ru_bdirect_overkings_dto_chars_PvPRating(o.get('initialRating'),b)
        b.writeInt(o.get('killCount'))
        b.writeInt(o.get('level'))
        b.writeInt(o.get('looseCount'))
        if o.get('mateIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishParticipantDto#mateIds")')
        b.writeInt(len(o.get('mateIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('mateIds') or []):
            b.writeLong(o.get('mateIds')[_loc3_])
            _loc3_ += 1
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishParticipantDto#name")')
        b.writeString(o.get('name'))
        if o.get('rating') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishParticipantDto#rating")')
        self.write_ru_bdirect_overkings_dto_chars_PvPRating(o.get('rating'),b)
        b.writeLong(o.get('winChanged'))
        b.writeInt(o.get('winCount'))

    def write_ru_bdirect_overkings_dto_arena_SkirmishRewardDto(self, o, b):
        _loc3_ = 0
        if o.get('achieves') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishRewardDto#achieves")')
        b.writeInt(len(o.get('achieves') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('achieves') or []):
            self.write_ru_bdirect_overkings_dto_arena_SkirmishAchieveDto(o.get('achieves')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('diamondPartReward'))
        b.writeInt(o.get('winPoints'))

    def write_ru_bdirect_overkings_dto_arena_SkirmishStateDto(self, o, b):
        b.writeInt(o.get('currentPlayers'))
        b.writeLong(o.get('finishTime'))
        b.writeInt(o.get('requiredPlayers'))
        if o.get('status') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishStateDto#status")')
        b.writeInt(eid(o.get('status')))

    def write_ru_bdirect_overkings_dto_arena_SkirmishesStateDto(self, o, b):
        _loc3_ = 0
        b.writeByte((1 if o.get('active') else 0))
        if not o.get('activeSkirmishId'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_services_InstanceId(o.get('activeSkirmishId'),b)
        if isnan_(o.get('ambushCharId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('ambushCharId'))
        if o.get('arenaState') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishesStateDto#arenaState")')
        b.writeInt(eid(o.get('arenaState')))
        if isnan_(o.get('pausedUntil')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('pausedUntil'))
        if not o.get('reward'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_arena_SkirmishRewardDto(o.get('reward'),b)
        if o.get('skirmishes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishesStateDto#skirmishes")')
        b.writeInt(len(o.get('skirmishes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('skirmishes') or []):
            self.write_ru_bdirect_overkings_dto_arena_SkirmishInfo(o.get('skirmishes')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_auction_AuctionLot(self, o, b):
        if isnan_(o.get('buyOutPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('buyOutPrice'))
        if o.get('creator') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuctionLot#creator")')
        b.writeString(o.get('creator'))
        b.writeLong(o.get('currentPrice'))
        b.writeLong(o.get('expirationTime'))
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuctionLot#item")')
        self.write_ru_bdirect_overkings_dto_items_ItemInstance(o.get('item'),b)
        b.writeLong(o.get('minNextBid'))
        if o.get('status') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuctionLot#status")')
        b.writeInt(eid(o.get('status')))

    def write_ru_bdirect_overkings_dto_auction_AuctionQuery(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('fromLevel'))
        if o.get('namePart') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuctionQuery#namePart")')
        b.writeString(o.get('namePart'))
        if not o.get('rarity'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('rarity')))
        if not o.get('reqCharClass'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('reqCharClass')))
        if o.get('scope') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuctionQuery#scope")')
        b.writeInt(eid(o.get('scope')))
        if o.get('sortFields') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuctionQuery#sortFields")')
        b.writeInt(len(o.get('sortFields') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('sortFields') or []):
            b.writeInt(eid(o.get('sortFields')[_loc3_]))
            _loc3_ += 1
        b.writeByte((1 if o.get('sortOrder') else 0))
        b.writeInt(o.get('toLevel'))

    def write_ru_bdirect_overkings_dto_b2b_HostInfo(self, o, b):
        if o.get('publicHostName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: HostInfo#publicHostName")')
        b.writeString(o.get('publicHostName'))
        if isnan_(o.get('publicPort')):
            raise ValueError('new SerialException("Non-null constraint violation: HostInfo#publicPort")')
        b.writeInt(o.get('publicPort'))
        if o.get('serverId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: HostInfo#serverId")')
        self.write_ru_bdirect_overkings_dto_b2b_ServerId(o.get('serverId'),b)

    def write_ru_bdirect_overkings_dto_b2b_ServerId(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_bank_BankContainersDiff(self, o, b):
        if o.get('containersDiff') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BankContainersDiff#containersDiff")')
        self.write_ru_bdirect_overkings_dto_items_ContainersDiff(o.get('containersDiff'),b)
        if isnan_(o.get('nextSlotPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('nextSlotPrice'))

    def write_ru_bdirect_overkings_dto_bank_BankState(self, o, b):
        _loc3_ = 0
        b.writeLong(o.get('balance'))
        if isnan_(o.get('chestsContainerId')):
            raise ValueError('new SerialException("Non-null constraint violation: BankState#chestsContainerId")')
        b.writeLong(o.get('chestsContainerId'))
        if o.get('containers') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BankState#containers")')
        b.writeInt(len(o.get('containers') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('containers') or []):
            self.write_ru_bdirect_overkings_dto_items_ContainerDiff(o.get('containers')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('nextSlotPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('nextSlotPrice'))
        b.writeInt(o.get('version'))

    def write_ru_bdirect_overkings_dto_bank_SharedBankDiff(self, o, b):
        b.writeLong(o.get('balance'))
        if not o.get('containersDiff'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_bank_BankContainersDiff(o.get('containersDiff'),b)
        b.writeInt(o.get('version'))

    def write_ru_bdirect_overkings_dto_battlefield_BFUnit(self, o, b):
        _loc3_ = 0
        if o.get('abilities') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BFUnit#abilities")')
        b.writeInt(len(o.get('abilities') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('abilities') or []):
            b.writeInt(eid(o.get('abilities')[_loc3_]))
            _loc3_ += 1
        if o.get('buffEffects') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BFUnit#buffEffects")')
        b.writeInt(len(o.get('buffEffects') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('buffEffects') or []):
            self.write_ru_bdirect_overkings_cmd_battlefield_ability_BuffInfo(o.get('buffEffects')[_loc3_],b)
            _loc3_ += 1
        if not o.get('character'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_chars_CharacterLiteDto(o.get('character'),b)
        b.writeInt(o.get('currentHitPoints'))
        b.writeInt(o.get('directionX'))
        b.writeInt(o.get('directionY'))
        if o.get('dotEffects') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BFUnit#dotEffects")')
        b.writeInt(len(o.get('dotEffects') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('dotEffects') or []):
            self.write_ru_bdirect_overkings_cmd_battlefield_ability_DotInfo(o.get('dotEffects')[_loc3_],b)
            _loc3_ += 1
        if not o.get('itemPrototypeIds'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemPrototypeIds') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemPrototypeIds') or []):
                b.writeLong(o.get('itemPrototypeIds')[_loc3_])
                _loc3_ += 1
        b.writeInt(o.get('level'))
        b.writeInt(o.get('maxHitPoints'))
        if not o.get('monster'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_battlefield_MonsterLite(o.get('monster'),b)
        if o.get('relation') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BFUnit#relation")')
        b.writeInt(eid(o.get('relation')))
        if o.get('stateEffects') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BFUnit#stateEffects")')
        b.writeInt(len(o.get('stateEffects') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('stateEffects') or []):
            self.write_ru_bdirect_overkings_dto_battlefield_UnitState(o.get('stateEffects')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('unitId')):
            raise ValueError('new SerialException("Non-null constraint violation: BFUnit#unitId")')
        b.writeLong(o.get('unitId'))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_dto_battlefield_BattlefieldAbilityInfo(self, o, b):
        b.writeInt(o.get('abilityFor'))
        if o.get('abilityStatName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldAbilityInfo#abilityStatName")')
        b.writeInt(eid(o.get('abilityStatName')))
        b.writeInt(o.get('cooldown'))
        b.writeByte((1 if o.get('enabled') else 0))
        b.writeInt(o.get('level'))
        b.writeInt(o.get('remainingCooldown'))

    def write_ru_bdirect_overkings_dto_battlefield_BattlefieldAirObject(self, o, b):
        b.writeInt(o.get('directionX'))
        b.writeInt(o.get('directionY'))
        b.writeInt(o.get('id'))
        b.writeInt(o.get('originX'))
        b.writeInt(o.get('originY'))
        b.writeLong(o.get('sourceId'))
        b.writeInt(o.get('speed'))
        if isnan_(o.get('targetId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('targetId'))

    def write_ru_bdirect_overkings_dto_battlefield_BattlefieldBag(self, o, b):
        b.writeLong(o.get('id'))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_dto_battlefield_BattlefieldContentInfo(self, o, b):
        _loc3_ = 0
        if o.get('backgroundImageId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldContentInfo#backgroundImageId")')
        b.writeInt(len(o.get('backgroundImageId') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('backgroundImageId') or []):
            b.writeLong(o.get('backgroundImageId')[_loc3_])
            _loc3_ += 1
        b.writeByte((1 if o.get('forceSilentMessages') else 0))
        if o.get('imageResources') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldContentInfo#imageResources")')
        b.writeInt(len(o.get('imageResources') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('imageResources') or []):
            b.writeLong(o.get('imageResources')[_loc3_])
            _loc3_ += 1
        if o.get('monsterVisualTypeAbilities') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldContentInfo#monsterVisualTypeAbilities")')
        b.writeInt(len(o.get('monsterVisualTypeAbilities') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('monsterVisualTypeAbilities') or []):
            self.write_ru_bdirect_overkings_dto_chars_VisualTypeWithAbilities(o.get('monsterVisualTypeAbilities')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('sectorDelta'))
        if o.get('sectorWidth') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldContentInfo#sectorWidth")')
        b.writeInt(len(o.get('sectorWidth') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('sectorWidth') or []):
            b.writeInt(o.get('sectorWidth')[_loc3_])
            _loc3_ += 1
        if o.get('topHeight') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldContentInfo#topHeight")')
        b.writeInt(len(o.get('topHeight') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('topHeight') or []):
            b.writeInt(o.get('topHeight')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_battlefield_BattlefieldCorpse(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('corpseCondition'))
        b.writeLong(o.get('corpseId'))
        b.writeInt(o.get('directionX'))
        b.writeInt(o.get('directionY'))
        if not o.get('filter'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('filter') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('filter') or []):
                b.writeFloat(o.get('filter')[_loc3_])
                _loc3_ += 1
        if isnan_(o.get('linkedObstacleId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('linkedObstacleId'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldCorpse#name")')
        b.writeString(o.get('name'))
        if isnan_(o.get('unitId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('unitId'))
        if not o.get('visiblePrototypeIds'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('visiblePrototypeIds') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('visiblePrototypeIds') or []):
                b.writeLong(o.get('visiblePrototypeIds')[_loc3_])
                _loc3_ += 1
        if o.get('visualType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldCorpse#visualType")')
        b.writeInt(eid(o.get('visualType')))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObject(self, o, b):
        b.writeLong(o.get('id'))
        b.writeInt(o.get('radius'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldGroundObject#type")')
        b.writeInt(eid(o.get('type')))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_dto_battlefield_BriefPlayerInfo(self, o, b):
        if o.get('charChass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BriefPlayerInfo#charChass")')
        b.writeInt(eid(o.get('charChass')))
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: BriefPlayerInfo#charId")')
        b.writeLong(o.get('charId'))
        b.writeByte((1 if o.get('enemy') else 0))
        b.writeByte((1 if o.get('killed') else 0))
        b.writeInt(o.get('level'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BriefPlayerInfo#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_battlefield_CharacterWithAbilities(self, o, b):
        _loc3_ = 0
        if o.get('abilities') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterWithAbilities#abilities")')
        b.writeInt(len(o.get('abilities') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('abilities') or []):
            b.writeInt(eid(o.get('abilities')[_loc3_]))
            _loc3_ += 1
        if isnan_(o.get('costumePrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('costumePrototypeId'))
        if o.get('visiblePrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterWithAbilities#visiblePrototypeIds")')
        b.writeInt(len(o.get('visiblePrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('visiblePrototypeIds') or []):
            b.writeLong(o.get('visiblePrototypeIds')[_loc3_])
            _loc3_ += 1
        if o.get('visualType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterWithAbilities#visualType")')
        b.writeInt(eid(o.get('visualType')))

    def write_ru_bdirect_overkings_dto_battlefield_FlashLine(self, o, b):
        b.writeInt(o.get('color'))
        b.writeInt(o.get('x1'))
        b.writeInt(o.get('x2'))
        b.writeInt(o.get('y1'))
        b.writeInt(o.get('y2'))

    def write_ru_bdirect_overkings_dto_battlefield_FocusState(self, o, b):
        b.writeByte((1 if o.get('allyFocusLocked') else 0))
        if isnan_(o.get('allyTargetId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('allyTargetId'))
        b.writeByte((1 if o.get('enemyFocusLocked') else 0))
        if isnan_(o.get('enemyTargetId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('enemyTargetId'))

    def write_ru_bdirect_overkings_dto_battlefield_LootingItemChange(self, o, b):
        if o.get('bet') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LootingItemChange#bet")')
        b.writeInt(eid(o.get('bet')))
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: LootingItemChange#charId")')
        b.writeLong(o.get('charId'))
        if not o.get('itemEssential'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('itemEssential'),b)

    def write_ru_bdirect_overkings_dto_battlefield_LootingItemState(self, o, b):
        b.writeInt(o.get('acceptRequestCount'))
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LootingItemState#item")')
        self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('item'),b)
        b.writeInt(o.get('needRequestCount'))
        b.writeInt(o.get('possibleBets'))
        b.writeInt(o.get('visibleBets'))
        if o.get('yourBet') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LootingItemState#yourBet")')
        b.writeInt(eid(o.get('yourBet')))

    def write_ru_bdirect_overkings_dto_battlefield_MonsterLite(self, o, b):
        _loc3_ = 0
        b.writeByte((1 if o.get('bossHitbar') else 0))
        b.writeByte((1 if o.get('dynamicLevel') else 0))
        if not o.get('filter'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('filter') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('filter') or []):
                b.writeFloat(o.get('filter')[_loc3_])
                _loc3_ += 1
        b.writeByte((1 if o.get('forceHideHitbar') else 0))
        b.writeInt(o.get('level'))
        if isnan_(o.get('linkedObstacleId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('linkedObstacleId'))
        if o.get('monsterKinds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MonsterLite#monsterKinds")')
        b.writeInt(len(o.get('monsterKinds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('monsterKinds') or []):
            b.writeInt(eid(o.get('monsterKinds')[_loc3_]))
            _loc3_ += 1
        if isnan_(o.get('parentId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('parentId'))
        if not o.get('parentName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('parentName'))
        b.writeByte((1 if o.get('parentPlayer') else 0))
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: MonsterLite#prototypeId")')
        b.writeLong(o.get('prototypeId'))
        if not o.get('summonAbilityIconName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('summonAbilityIconName')))
        if isnan_(o.get('summonItemPrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('summonItemPrototypeId'))
        if o.get('textresourceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MonsterLite#textresourceId")')
        b.writeString(o.get('textresourceId'))
        if not o.get('visiblePrototypeIds'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('visiblePrototypeIds') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('visiblePrototypeIds') or []):
                b.writeLong(o.get('visiblePrototypeIds')[_loc3_])
                _loc3_ += 1
        if o.get('visualClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MonsterLite#visualClass")')
        b.writeInt(eid(o.get('visualClass')))
        if not o.get('visualTypeEffect'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('visualTypeEffect')))

    def write_ru_bdirect_overkings_dto_battlefield_Obstacle(self, o, b):
        b.writeByte((1 if o.get('clickable') else 0))
        b.writeLong(o.get('id'))
        b.writeByte((1 if o.get('isBackgroundObject') else 0))
        b.writeLong(o.get('resourceId'))
        if not o.get('role'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('role')))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))

    def write_ru_bdirect_overkings_dto_battlefield_ProcAbilityInfo(self, o, b):
        if not o.get('activationCause'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('activationCause')))
        if not o.get('executionType'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('executionType')))

    def write_ru_bdirect_overkings_dto_battlefield_UnitState(self, o, b):
        if o.get('statFirstName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UnitState#statFirstName")')
        b.writeInt(eid(o.get('statFirstName')))
        b.writeLong(o.get('value'))

    def write_ru_bdirect_overkings_dto_castles_CastleImmutableDto(self, o, b):
        if isnan_(o.get('castleId')):
            raise ValueError('new SerialException("Non-null constraint violation: CastleImmutableDto#castleId")')
        b.writeLong(o.get('castleId'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleImmutableDto#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_castles_CastleLiteDto(self, o, b):
        if isnan_(o.get('castleId')):
            raise ValueError('new SerialException("Non-null constraint violation: CastleLiteDto#castleId")')
        b.writeLong(o.get('castleId'))
        b.writeInt(o.get('level'))
        if isnan_(o.get('locationId')):
            raise ValueError('new SerialException("Non-null constraint violation: CastleLiteDto#locationId")')
        b.writeInt(o.get('locationId'))
        b.writeInt(o.get('maxLevel'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleLiteDto#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_chars_BackgroundProfileGiftDto(self, o, b):
        b.writeLong(o.get('millisSinceCreation'))
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: BackgroundProfileGiftDto#prototypeId")')
        b.writeLong(o.get('prototypeId'))

    def write_ru_bdirect_overkings_dto_chars_CharIdWithClass(self, o, b):
        if o.get('charClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharIdWithClass#charClass")')
        b.writeInt(eid(o.get('charClass')))
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: CharIdWithClass#charId")')
        b.writeLong(o.get('charId'))

    def write_ru_bdirect_overkings_dto_chars_CharacterAwaitingDeletion(self, o, b):
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: CharacterAwaitingDeletion#id")')
        b.writeLong(o.get('id'))
        b.writeLong(o.get('millisTillDelete'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterAwaitingDeletion#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_chars_CharacterBalance(self, o, b):
        b.writeLong(o.get('money'))
        b.writeLong(o.get('platinum'))

    def write_ru_bdirect_overkings_dto_chars_CharacterInfo(self, o, b):
        if o.get('character') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterInfo#character")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterLiteDto(o.get('character'),b)
        if not o.get('clanName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('clanName'))
        b.writeByte((1 if o.get('enabled') else 0))
        b.writeLong(o.get('lastLogin'))
        if isnan_(o.get('regionId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('regionId'))
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterInfo#stats")')
        self.write_ru_bdirect_overkings_dto_chars_CharacterStatsDto(o.get('stats'),b)

    def write_ru_bdirect_overkings_dto_chars_CharacterLiteDto(self, o, b):
        _loc3_ = 0
        b.writeLong(o.get('accountId'))
        if isnan_(o.get('badgeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('badgeId'))
        if o.get('clazz') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterLiteDto#clazz")')
        b.writeInt(eid(o.get('clazz')))
        if isnan_(o.get('costumePrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('costumePrototypeId'))
        b.writeInt(o.get('dealerRank'))
        b.writeInt(o.get('defendLevel'))
        b.writeByte((1 if o.get('enabled') else 0))
        if isnan_(o.get('equipmentBagId')):
            raise ValueError('new SerialException("Non-null constraint violation: CharacterLiteDto#equipmentBagId")')
        b.writeLong(o.get('equipmentBagId'))
        b.writeLong(o.get('expirience'))
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: CharacterLiteDto#id")')
        b.writeLong(o.get('id'))
        b.writeInt(o.get('level'))
        b.writeInt(o.get('locationId'))
        b.writeInt(o.get('mapNodeId'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterLiteDto#name")')
        b.writeString(o.get('name'))
        b.writeLong(o.get('nextLevelExpirience'))
        b.writeLong(o.get('nextPvpLevelPoints'))
        b.writeLong(o.get('prevLevelExpirience'))
        b.writeInt(o.get('pvpLevel'))
        b.writeInt(o.get('rankForItems'))
        b.writeLong(o.get('rankForItemsUntil'))
        b.writeDouble(o.get('ratingPoints'))
        b.writeLong(o.get('statusPoints'))
        if o.get('visiblePrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterLiteDto#visiblePrototypeIds")')
        b.writeInt(len(o.get('visiblePrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('visiblePrototypeIds') or []):
            b.writeLong(o.get('visiblePrototypeIds')[_loc3_])
            _loc3_ += 1
        if o.get('visualType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterLiteDto#visualType")')
        b.writeInt(eid(o.get('visualType')))

    def write_ru_bdirect_overkings_dto_chars_CharacterProgressInfo(self, o, b):
        _loc3_ = 0
        if o.get('castleBuffs') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterProgressInfo#castleBuffs")')
        b.writeInt(len(o.get('castleBuffs') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('castleBuffs') or []):
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('castleBuffs')[_loc3_],b)
            _loc3_ += 1
        if o.get('ownedCastleNames') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterProgressInfo#ownedCastleNames")')
        b.writeInt(len(o.get('ownedCastleNames') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('ownedCastleNames') or []):
            b.writeString(o.get('ownedCastleNames')[_loc3_])
            _loc3_ += 1
        if o.get('uniqueEvents') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterProgressInfo#uniqueEvents")')
        b.writeInt(len(o.get('uniqueEvents') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('uniqueEvents') or []):
            self.write_ru_bdirect_overkings_dto_chars_UniqueEvent(o.get('uniqueEvents')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_chars_CharacterPublic(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('badgeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('badgeId'))
        if o.get('clazz') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPublic#clazz")')
        b.writeInt(eid(o.get('clazz')))
        if isnan_(o.get('costumePrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('costumePrototypeId'))
        b.writeInt(o.get('dealerRank'))
        b.writeByte((1 if o.get('enabled') else 0))
        if isnan_(o.get('equipmentBagId')):
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPublic#equipmentBagId")')
        b.writeLong(o.get('equipmentBagId'))
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPublic#id")')
        b.writeLong(o.get('id'))
        b.writeInt(o.get('level'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPublic#name")')
        b.writeString(o.get('name'))
        b.writeLong(o.get('nextPvpLevelPoints'))
        b.writeInt(o.get('pvpLevel'))
        b.writeInt(o.get('rankForItems'))
        b.writeLong(o.get('rankForItemsUntil'))
        b.writeDouble(o.get('ratingPoints'))
        b.writeLong(o.get('statusPoints'))
        if o.get('visiblePrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPublic#visiblePrototypeIds")')
        b.writeInt(len(o.get('visiblePrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('visiblePrototypeIds') or []):
            b.writeLong(o.get('visiblePrototypeIds')[_loc3_])
            _loc3_ += 1
        if o.get('visualType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPublic#visualType")')
        b.writeInt(eid(o.get('visualType')))

    def write_ru_bdirect_overkings_dto_chars_CharacterStatMultiplier(self, o, b):
        _loc3_ = 0
        if o.get('charClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterStatMultiplier#charClass")')
        b.writeInt(eid(o.get('charClass')))
        if o.get('multipliers') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterStatMultiplier#multipliers")')
        b.writeInt(len(o.get('multipliers') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('multipliers') or []):
            b.writeDouble(o.get('multipliers')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_chars_CharacterStatsDto(self, o, b):
        if o.get('baseStats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterStatsDto#baseStats")')
        self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('baseStats'),b)
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterStatsDto#stats")')
        self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('stats'),b)

    def write_ru_bdirect_overkings_dto_chars_DropRestrictions(self, o, b):
        b.writeByte((1 if o.get('bossDropLocked') else 0))
        if not o.get('exhaustion'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('exhaustion')))
        b.writeByte((1 if o.get('experienceGrowthDisabled') else 0))
        b.writeDouble(o.get('maxDropPenaltyK'))
        b.writeDouble(o.get('minDropPenaltyK'))
        b.writeLong(o.get('premiumUntil'))

    def write_ru_bdirect_overkings_dto_chars_GroupInfo(self, o, b):
        _loc3_ = 0
        if o.get('members') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupInfo#members")')
        b.writeInt(len(o.get('members') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('members') or []):
            self.write_ru_bdirect_overkings_dto_chars_GroupMember(o.get('members')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('owner')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupInfo#owner")')
        b.writeLong(o.get('owner'))

    def write_ru_bdirect_overkings_dto_chars_GroupMember(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMember#charId")')
        b.writeLong(o.get('charId'))
        if isnan_(o.get('costumePrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('costumePrototypeId'))
        if isnan_(o.get('locationId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMember#locationId")')
        b.writeInt(o.get('locationId'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupMember#name")')
        b.writeString(o.get('name'))
        if isnan_(o.get('nodeId')):
            raise ValueError('new SerialException("Non-null constraint violation: GroupMember#nodeId")')
        b.writeInt(o.get('nodeId'))
        if not o.get('servicePoint'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePoint'),b)
        if o.get('visiblePrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupMember#visiblePrototypeIds")')
        b.writeInt(len(o.get('visiblePrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('visiblePrototypeIds') or []):
            b.writeLong(o.get('visiblePrototypeIds')[_loc3_])
            _loc3_ += 1
        if o.get('visualType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GroupMember#visualType")')
        b.writeInt(eid(o.get('visualType')))

    def write_ru_bdirect_overkings_dto_chars_ProfileGiftDto(self, o, b):
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: ProfileGiftDto#id")')
        b.writeLong(o.get('id'))
        if not o.get('message'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('message'))
        b.writeLong(o.get('millisSinceCreation'))
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: ProfileGiftDto#prototypeId")')
        b.writeLong(o.get('prototypeId'))
        if not o.get('senderCharName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('senderCharName'))
        if o.get('visibility') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProfileGiftDto#visibility")')
        b.writeInt(eid(o.get('visibility')))

    def write_ru_bdirect_overkings_dto_chars_PvPQuota(self, o, b):
        b.writeInt(o.get('currentKills'))
        b.writeInt(o.get('currentPenalty'))
        b.writeInt(o.get('currentUniqueKills'))
        b.writeInt(o.get('maxKills'))
        b.writeInt(o.get('maxPenalty'))
        b.writeInt(o.get('maxUniqueKills'))
        b.writeInt(o.get('seasonsAvoided'))
        b.writeLong(o.get('timeLeft'))

    def write_ru_bdirect_overkings_dto_chars_PvPRating(self, o, b):
        b.writeDouble(o.get('absolutePoints'))
        b.writeInt(o.get('rank'))

    def write_ru_bdirect_overkings_dto_chars_PvPStats(self, o, b):
        b.writeInt(o.get('ambushAttacksLost'))
        b.writeInt(o.get('ambushAttacksWon'))
        b.writeInt(o.get('ambushDefendsLost'))
        b.writeInt(o.get('ambushDefendsWon'))
        b.writeInt(o.get('attacksLost'))
        b.writeInt(o.get('attacksWon'))
        b.writeInt(o.get('canAttackMaxLevel'))
        b.writeInt(o.get('canAttackMaxRecommendedLevel'))
        b.writeInt(o.get('canAttackMinLevel'))
        b.writeInt(o.get('canBeAttackedMaxDefaultLevel'))
        b.writeInt(o.get('canBeAttackedMaxLevel'))
        b.writeInt(o.get('canBeAttackedMinLevel'))
        b.writeInt(o.get('defendsLost'))
        b.writeInt(o.get('defendsWon'))
        b.writeInt(o.get('duelsLost'))
        b.writeInt(o.get('duelsWon'))
        b.writeInt(o.get('groupDuelsLost'))
        b.writeInt(o.get('groupDuelsWon'))
        if o.get('quota') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PvPStats#quota")')
        self.write_ru_bdirect_overkings_dto_chars_PvPQuota(o.get('quota'),b)

    def write_ru_bdirect_overkings_dto_chars_TooltipCharacterInfo(self, o, b):
        if o.get('charClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TooltipCharacterInfo#charClass")')
        b.writeInt(eid(o.get('charClass')))
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TooltipCharacterInfo#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)
        if not o.get('clanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('clanInfo'),b)
        b.writeByte((1 if o.get('dealer') else 0))
        b.writeByte((1 if o.get('isCustodian') else 0))
        b.writeByte((1 if o.get('isUnderscored') else 0))
        b.writeInt(o.get('level'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TooltipCharacterInfo#name")')
        b.writeString(o.get('name'))
        b.writeInt(o.get('pvpLevel'))
        if o.get('socialLink') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TooltipCharacterInfo#socialLink")')
        self.write_ru_bdirect_overkings_dto_social_ServerSocialLink(o.get('socialLink'),b)

    def write_ru_bdirect_overkings_dto_chars_UniqueEvent(self, o, b):
        if o.get('difficultyLevel') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UniqueEvent#difficultyLevel")')
        b.writeInt(eid(o.get('difficultyLevel')))
        b.writeLong(o.get('duration'))
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: UniqueEvent#id")')
        b.writeLong(o.get('id'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UniqueEvent#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_chars_VisualTypeWithAbilities(self, o, b):
        _loc3_ = 0
        if o.get('abilities') == None:
            raise ValueError('new SerialException("Non-null constraint violation: VisualTypeWithAbilities#abilities")')
        b.writeInt(len(o.get('abilities') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('abilities') or []):
            b.writeInt(eid(o.get('abilities')[_loc3_]))
            _loc3_ += 1
        if o.get('visualType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: VisualTypeWithAbilities#visualType")')
        b.writeInt(eid(o.get('visualType')))

    def write_ru_bdirect_overkings_dto_chars_achieve_AbstractAchieveDto(self, o, b):
        _loc3_ = 0
        if o.get('description') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractAchieveDto#description")')
        b.writeString(o.get('description'))
        b.writeLong(o.get('gainTime'))
        if isnan_(o.get('imageId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractAchieveDto#imageId")')
        b.writeLong(o.get('imageId'))
        b.writeInt(o.get('level'))
        if o.get('provideAchievePoints') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractAchieveDto#provideAchievePoints")')
        b.writeInt(len(o.get('provideAchievePoints') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('provideAchievePoints') or []):
            b.writeInt(o.get('provideAchievePoints')[_loc3_])
            _loc3_ += 1
        if o.get('rarity') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractAchieveDto#rarity")')
        b.writeInt(eid(o.get('rarity')))
        if o.get('text') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractAchieveDto#text")')
        b.writeString(o.get('text'))

    def write_ru_bdirect_overkings_dto_chars_achieve_AbstractAchieveGroupDto(self, o, b):
        b.writeInt(o.get('currentAchievePoints'))
        if isnan_(o.get('imageId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractAchieveGroupDto#imageId")')
        b.writeLong(o.get('imageId'))
        b.writeInt(o.get('maxAchievePoints'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractAchieveGroupDto#name")')
        b.writeInt(eid(o.get('name')))
        if o.get('text') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractAchieveGroupDto#text")')
        b.writeString(o.get('text'))

    def write_ru_bdirect_overkings_dto_chars_achieve_CharacterAchievesDto(self, o, b):
        _loc3_ = 0
        if o.get('concurrentGroups') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterAchievesDto#concurrentGroups")')
        b.writeInt(len(o.get('concurrentGroups') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('concurrentGroups') or []):
            self.write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveGroupDto(o.get('concurrentGroups')[_loc3_],b)
            _loc3_ += 1
        if o.get('progressGroups') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterAchievesDto#progressGroups")')
        b.writeInt(len(o.get('progressGroups') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('progressGroups') or []):
            self.write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveGroupDto(o.get('progressGroups')[_loc3_],b)
            _loc3_ += 1
        b.writeLong(o.get('totalPoints'))

    def write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveDto(self, o, b):
        _loc3_ = 0
        if not o.get('bonusItems'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('bonusItems'),b)
        if not o.get('bonusStat'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('bonusStat'),b)
        if o.get('description') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveDto#description")')
        b.writeString(o.get('description'))
        b.writeLong(o.get('gainTime'))
        if isnan_(o.get('imageId')):
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveDto#imageId")')
        b.writeLong(o.get('imageId'))
        if not o.get('leaderName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('leaderName'))
        if isnan_(o.get('leaderPoints')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('leaderPoints'))
        b.writeInt(o.get('level'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveDto#name")')
        b.writeInt(eid(o.get('name')))
        if not o.get('ownerName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('ownerName'))
        if isnan_(o.get('points')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('points'))
        if o.get('provideAchievePoints') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveDto#provideAchievePoints")')
        b.writeInt(len(o.get('provideAchievePoints') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('provideAchievePoints') or []):
            b.writeInt(o.get('provideAchievePoints')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('provideStatusPoints'))
        if o.get('rarity') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveDto#rarity")')
        b.writeInt(eid(o.get('rarity')))
        if o.get('text') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveDto#text")')
        b.writeString(o.get('text'))
        b.writeLong(o.get('timeLeft'))

    def write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveGroupDto(self, o, b):
        _loc3_ = 0
        if o.get('achieves') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveGroupDto#achieves")')
        b.writeInt(len(o.get('achieves') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('achieves') or []):
            self.write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveDto(o.get('achieves')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('currentAchievePoints'))
        if isnan_(o.get('imageId')):
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveGroupDto#imageId")')
        b.writeLong(o.get('imageId'))
        b.writeInt(o.get('maxAchievePoints'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveGroupDto#name")')
        b.writeInt(eid(o.get('name')))
        b.writeInt(o.get('rewardStatusPoints'))
        if o.get('text') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ConcurrentAchieveGroupDto#text")')
        b.writeString(o.get('text'))

    def write_ru_bdirect_overkings_dto_chars_achieve_DampCharacterResult(self, o, b):
        b.writeInt(o.get('dampsRemained'))
        b.writeLong(o.get('duration'))
        if not o.get('error'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('error')))
        b.writeLong(o.get('timeStamp'))

    def write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveDto(self, o, b):
        _loc3_ = 0
        if o.get('description') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveDto#description")')
        b.writeString(o.get('description'))
        b.writeLong(o.get('gainTime'))
        if isnan_(o.get('imageId')):
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveDto#imageId")')
        b.writeLong(o.get('imageId'))
        b.writeInt(o.get('level'))
        b.writeInt(o.get('maxProgress'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveDto#name")')
        b.writeInt(eid(o.get('name')))
        b.writeInt(o.get('progress'))
        if o.get('provideAchievePoints') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveDto#provideAchievePoints")')
        b.writeInt(len(o.get('provideAchievePoints') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('provideAchievePoints') or []):
            b.writeInt(o.get('provideAchievePoints')[_loc3_])
            _loc3_ += 1
        if o.get('rarity') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveDto#rarity")')
        b.writeInt(eid(o.get('rarity')))
        if o.get('text') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveDto#text")')
        b.writeString(o.get('text'))
        b.writeInt(o.get('x'))
        b.writeInt(o.get('y'))
        b.writeInt(o.get('z'))

    def write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveGroupDto(self, o, b):
        _loc3_ = 0
        if o.get('achieves') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveGroupDto#achieves")')
        b.writeInt(len(o.get('achieves') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('achieves') or []):
            self.write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveDto(o.get('achieves')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('currentAchievePoints'))
        if isnan_(o.get('imageId')):
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveGroupDto#imageId")')
        b.writeLong(o.get('imageId'))
        b.writeInt(o.get('maxAchievePoints'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveGroupDto#name")')
        b.writeInt(eid(o.get('name')))
        if o.get('rewards') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveGroupDto#rewards")')
        b.writeInt(len(o.get('rewards') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('rewards') or []):
            self.write_ru_bdirect_overkings_dto_chars_achieve_RewardDto(o.get('rewards')[_loc3_],b)
            _loc3_ += 1
        if o.get('text') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProgressAchieveGroupDto#text")')
        b.writeString(o.get('text'))

    def write_ru_bdirect_overkings_dto_chars_achieve_RewardDto(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('damps'))
        b.writeInt(o.get('fabled'))
        b.writeInt(o.get('godlike'))
        b.writeInt(o.get('legendary'))
        b.writeInt(o.get('level'))
        b.writeInt(o.get('requiredAchievePoints'))
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RewardDto#stats")')
        b.writeInt(len(o.get('stats') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('stats') or []):
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('stats')[_loc3_],b)
            _loc3_ += 1
        if o.get('text') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RewardDto#text")')
        b.writeString(o.get('text'))

    def write_ru_bdirect_overkings_dto_chars_events_CharEvent(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('balance')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('balance'))
        if isnan_(o.get('balanceDelta')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('balanceDelta'))
        b.writeByte((1 if o.get('becameEnabledForPvP') else 0))
        if isnan_(o.get('expDelta')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('expDelta'))
        if not o.get('finishNPCName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('finishNPCName'))
        if not o.get('itemIds'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemIds') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemIds') or []):
                b.writeLong(o.get('itemIds')[_loc3_])
                _loc3_ += 1
        if not o.get('items'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('items') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('items') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('items')[_loc3_],b)
                _loc3_ += 1
        if isnan_(o.get('level')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('level'))
        if isnan_(o.get('moneySource')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('moneySource'))
        if isnan_(o.get('moneySourceValue')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeDouble(o.get('moneySourceValue'))
        if isnan_(o.get('nextLevelExpirience')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('nextLevelExpirience'))
        if not o.get('objectivePrototype'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write(o.get('objectivePrototype'),b)
        if not o.get('objectiveStatus'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_quests_objectives_QuestObjectiveStatus(o.get('objectiveStatus'),b)
        if isnan_(o.get('prevLevelExpirience')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('prevLevelExpirience'))
        if not o.get('pvp'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_chars_events_CharEventRating(o.get('pvp'),b)
        if not o.get('questName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('questName'))
        if isnan_(o.get('questPrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('questPrototypeId'))
        if not o.get('questStatus'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('questStatus')))
        if not o.get('stats'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('stats'),b)
        if isnan_(o.get('statusPointsDelta')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('statusPointsDelta'))
        if isnan_(o.get('tax')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('tax'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharEvent#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_chars_events_CharEventRating(self, o, b):
        b.writeDouble(o.get('currentRankPoints'))
        b.writeLong(o.get('maxRankPoints'))
        if isnan_(o.get('neededLevelForRatingGain')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('neededLevelForRatingGain'))
        b.writeByte((1 if o.get('newMaxPvPLevel') else 0))
        b.writeInt(o.get('pvpLevel'))
        b.writeInt(o.get('rankForItems'))
        b.writeLong(o.get('rankForItemsUntil'))
        b.writeDouble(o.get('ratingPointsDelta'))

    def write_ru_bdirect_overkings_dto_chat_AbstractChannelIdDto(self, o, b):
        pass

    def write_ru_bdirect_overkings_dto_chat_BattlefieldChannelIdDto(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldChannelIdDto#charId")')
        b.writeLong(o.get('charId'))

    def write_ru_bdirect_overkings_dto_chat_BattlefieldMessage(self, o, b):
        _loc3_ = 0
        if o.get('notify') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldMessage#notify")')
        self.write(o.get('notify'),b)
        if o.get('users') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldMessage#users")')
        b.writeInt(len(o.get('users') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('users') or []):
            self.write_ru_bdirect_overkings_dto_chat_BattlefieldUser(o.get('users')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_chat_BattlefieldUser(self, o, b):
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: BattlefieldUser#id")')
        b.writeLong(o.get('id'))
        if isnan_(o.get('monsterPrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('monsterPrototypeId'))
        if not o.get('name'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_chat_ChannelLocator(self, o, b):
        if not o.get('id'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('id'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelLocator#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_chat_ChannelUser(self, o, b):
        if o.get('clazz') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUser#clazz")')
        b.writeInt(eid(o.get('clazz')))
        if o.get('id') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUser#id")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('id'),b)
        if o.get('info') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUser#info")')
        self.write_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo(o.get('info'),b)
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChannelUser#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_chat_ChatChannelDto(self, o, b):
        _loc3_ = 0
        if o.get('channelLocator') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatChannelDto#channelLocator")')
        self.write_ru_bdirect_overkings_dto_chat_ChannelLocator(o.get('channelLocator'),b)
        if o.get('history') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatChannelDto#history")')
        b.writeInt(len(o.get('history') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('history') or []):
            self.write_ru_bdirect_overkings_dto_chat_ChatMessage(o.get('history')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('subChannelsCount'))
        b.writeInt(o.get('subId'))
        if o.get('users') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatChannelDto#users")')
        b.writeInt(len(o.get('users') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('users') or []):
            self.write_ru_bdirect_overkings_dto_chat_ChannelUser(o.get('users')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_chat_ChatHistoryData(self, o, b):
        _loc3_ = 0
        if o.get('charNames') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatHistoryData#charNames")')
        b.writeInt(len(o.get('charNames') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('charNames') or []):
            b.writeString(o.get('charNames')[_loc3_])
            _loc3_ += 1
        if o.get('monsterPrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatHistoryData#monsterPrototypeIds")')
        b.writeInt(len(o.get('monsterPrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('monsterPrototypeIds') or []):
            b.writeLong(o.get('monsterPrototypeIds')[_loc3_])
            _loc3_ += 1
        if o.get('monsterUnitIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatHistoryData#monsterUnitIds")')
        b.writeInt(len(o.get('monsterUnitIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('monsterUnitIds') or []):
            b.writeLong(o.get('monsterUnitIds')[_loc3_])
            _loc3_ += 1
        if o.get('notifies') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatHistoryData#notifies")')
        self.writeList(o.get('notifies'),b)
        if o.get('userUnitIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ChatHistoryData#userUnitIds")')
        b.writeInt(len(o.get('userUnitIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('userUnitIds') or []):
            b.writeLong(o.get('userUnitIds')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_chat_ChatMessage(self, o, b):
        if not o.get('battlefieldMessage'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_chat_BattlefieldMessage(o.get('battlefieldMessage'),b)
        b.writeByte((1 if o.get('broadcast') else 0))
        b.writeByte((1 if o.get('deleted') else 0))
        if not o.get('fromCharId'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('fromCharId'),b)
        if not o.get('fromCharName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('fromCharName'))
        b.writeByte((1 if o.get('fromDealer') else 0))
        b.writeByte((1 if o.get('inBold') else 0))
        if not o.get('text'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('text'))
        b.writeLong(o.get('timestamp'))

    def write_ru_bdirect_overkings_dto_chat_CommunityChannelIdDto(self, o, b):
        if isnan_(o.get('communityId')):
            raise ValueError('new SerialException("Non-null constraint violation: CommunityChannelIdDto#communityId")')
        b.writeLong(o.get('communityId'))
        b.writeInt(o.get('subId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CommunityChannelIdDto#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_chat_CustodiansChannelIdDto(self, o, b):
        pass

    def write_ru_bdirect_overkings_dto_chat_DirtyLanguageChannelIdDto(self, o, b):
        pass

    def write_ru_bdirect_overkings_dto_chat_ExternalAccountPrivateChannelIdDto(self, o, b):
        if o.get('greaterExternalId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExternalAccountPrivateChannelIdDto#greaterExternalId")')
        b.writeString(o.get('greaterExternalId'))
        if o.get('lesserExternalId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExternalAccountPrivateChannelIdDto#lesserExternalId")')
        b.writeString(o.get('lesserExternalId'))

    def write_ru_bdirect_overkings_dto_chat_ForbiddenChannelIdDto(self, o, b):
        pass

    def write_ru_bdirect_overkings_dto_chat_HelpChannelIdDto(self, o, b):
        b.writeInt(o.get('subId'))

    def write_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo(self, o, b):
        if isnan_(o.get('badgeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('badgeId'))
        if isnan_(o.get('bossDropLockedUntil')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('bossDropLockedUntil'))
        b.writeInt(o.get('charPower'))
        if not o.get('clanInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_clans_ClanInfoLite(o.get('clanInfo'),b)
        b.writeByte((1 if o.get('dealer') else 0))
        b.writeByte((1 if o.get('isCustodian') else 0))
        b.writeByte((1 if o.get('isUnderscored') else 0))
        b.writeInt(o.get('level'))
        b.writeInt(o.get('pvpLevel'))
        if o.get('socialLink') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OnlineCharacterInfo#socialLink")')
        self.write_ru_bdirect_overkings_dto_social_ServerSocialLink(o.get('socialLink'),b)

    def write_ru_bdirect_overkings_dto_chat_PrivateChannelIdDto(self, o, b):
        if isnan_(o.get('greaterUserId')):
            raise ValueError('new SerialException("Non-null constraint violation: PrivateChannelIdDto#greaterUserId")')
        b.writeLong(o.get('greaterUserId'))
        if isnan_(o.get('lesserUserId')):
            raise ValueError('new SerialException("Non-null constraint violation: PrivateChannelIdDto#lesserUserId")')
        b.writeLong(o.get('lesserUserId'))

    def write_ru_bdirect_overkings_dto_chat_PublicCommonChannelIdDto(self, o, b):
        pass

    def write_ru_bdirect_overkings_dto_chat_PublicLfGChannelIdDto(self, o, b):
        pass

    def write_ru_bdirect_overkings_dto_chat_PublicTradeChannelIdDto(self, o, b):
        pass

    def write_ru_bdirect_overkings_dto_chat_SeparatedChannelIdDto(self, o, b):
        if o.get('id') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SeparatedChannelIdDto#id")')
        b.writeString(o.get('id'))

    def write_ru_bdirect_overkings_dto_chat_TournamentChannelIdDto(self, o, b):
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentChannelIdDto#id")')
        b.writeLong(o.get('id'))

    def write_ru_bdirect_overkings_dto_clans_ClanAwardOwner(self, o, b):
        if o.get('award') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanAwardOwner#award")')
        b.writeInt(eid(o.get('award')))
        if o.get('clanName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanAwardOwner#clanName")')
        self.write_ru_bdirect_overkings_dto_clans_ClanNameInfo(o.get('clanName'),b)

    def write_ru_bdirect_overkings_dto_clans_ClanInfoLite(self, o, b):
        if isnan_(o.get('clanId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanInfoLite#clanId")')
        b.writeLong(o.get('clanId'))
        if isnan_(o.get('emblemId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('emblemId'))
        b.writeInt(o.get('level'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanInfoLite#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_clans_ClanLevelDto(self, o, b):
        b.writeInt(o.get('bankSlotsDelta'))
        b.writeLong(o.get('diamondPrice'))
        b.writeInt(o.get('level'))
        b.writeInt(o.get('maxSize'))

    def write_ru_bdirect_overkings_dto_clans_ClanMemberInfo(self, o, b):
        if o.get('clanInfo') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberInfo#clanInfo")')
        self.write_ru_bdirect_overkings_dto_clans_PublicClanInfo(o.get('clanInfo'),b)
        b.writeLong(o.get('joinTimestamp'))
        if o.get('role') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMemberInfo#role")')
        self.write_ru_bdirect_overkings_dto_clans_ClanRoleDto(o.get('role'),b)

    def write_ru_bdirect_overkings_dto_clans_ClanMembersListItem(self, o, b):
        _loc3_ = 0
        b.writeLong(o.get('charId'))
        if o.get('charName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMembersListItem#charName")')
        b.writeString(o.get('charName'))
        if o.get('clazz') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMembersListItem#clazz")')
        b.writeInt(eid(o.get('clazz')))
        if isnan_(o.get('diamondTax')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('diamondTax'))
        b.writeInt(o.get('level'))
        b.writeLong(o.get('locationId'))
        b.writeByte((1 if o.get('online') else 0))
        b.writeLong(o.get('roleId'))
        if o.get('weeklyDiamondFees') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanMembersListItem#weeklyDiamondFees")')
        b.writeInt(len(o.get('weeklyDiamondFees') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('weeklyDiamondFees') or []):
            b.writeLong(o.get('weeklyDiamondFees')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_clans_ClanNameInfo(self, o, b):
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanNameInfo#id")')
        b.writeLong(o.get('id'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanNameInfo#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_clans_ClanRoleDto(self, o, b):
        _loc3_ = 0
        b.writeLong(o.get('clanId'))
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        b.writeLong(o.get('id'))
        if not o.get('name'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('name'))
        if o.get('permissions') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanRoleDto#permissions")')
        b.writeInt(len(o.get('permissions') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('permissions') or []):
            b.writeInt(eid(o.get('permissions')[_loc3_]))
            _loc3_ += 1
        if o.get('roleType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanRoleDto#roleType")')
        b.writeInt(eid(o.get('roleType')))

    def write_ru_bdirect_overkings_dto_clans_PublicClanInfo(self, o, b):
        if isnan_(o.get('clanId')):
            raise ValueError('new SerialException("Non-null constraint violation: PublicClanInfo#clanId")')
        b.writeLong(o.get('clanId'))
        b.writeInt(o.get('currentSize'))
        if o.get('description') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PublicClanInfo#description")')
        b.writeString(o.get('description'))
        if isnan_(o.get('emblemId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('emblemId'))
        if isnan_(o.get('leaderCharId')):
            raise ValueError('new SerialException("Non-null constraint violation: PublicClanInfo#leaderCharId")')
        b.writeLong(o.get('leaderCharId'))
        if o.get('leaderName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PublicClanInfo#leaderName")')
        b.writeString(o.get('leaderName'))
        b.writeInt(o.get('level'))
        b.writeInt(o.get('maxSize'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PublicClanInfo#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_cluster_AbstractInvokeMethodCommand(self, o, b):
        if o.get('arguments') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractInvokeMethodCommand#arguments")')
        self.writeList(o.get('arguments'),b)
        if o.get('methodId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractInvokeMethodCommand#methodId")')
        self.write_ru_bdirect_overkings_dto_cluster_GlobalMethodId(o.get('methodId'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_dto_cluster_B2CInvocationResult(self, o, b):
        b.writeByte((1 if o.get('error') else 0))
        b.writeInt(o.get('replyOn'))
        if not o.get('result'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write(o.get('result'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_dto_cluster_B2CInvokeMethodCommand(self, o, b):
        if o.get('arguments') == None:
            raise ValueError('new SerialException("Non-null constraint violation: B2CInvokeMethodCommand#arguments")')
        self.writeList(o.get('arguments'),b)
        if o.get('methodId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: B2CInvokeMethodCommand#methodId")')
        self.write_ru_bdirect_overkings_dto_cluster_GlobalMethodId(o.get('methodId'),b)
        b.writeInt(o.get('seqId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: B2CInvokeMethodCommand#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_cluster_C2BInvokeMethodCommand(self, o, b):
        if o.get('arguments') == None:
            raise ValueError('new SerialException("Non-null constraint violation: C2BInvokeMethodCommand#arguments")')
        self.writeList(o.get('arguments'),b)
        if o.get('methodId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: C2BInvokeMethodCommand#methodId")')
        self.write_ru_bdirect_overkings_dto_cluster_GlobalMethodId(o.get('methodId'),b)
        b.writeInt(o.get('seqId'))

    def write_ru_bdirect_overkings_dto_cluster_GlobalMethodId(self, o, b):
        if isnan_(o.get('interfaceId')):
            raise ValueError('new SerialException("Non-null constraint violation: GlobalMethodId#interfaceId")')
        b.writeInt(o.get('interfaceId'))
        if isnan_(o.get('methodId')):
            raise ValueError('new SerialException("Non-null constraint violation: GlobalMethodId#methodId")')
        b.writeInt(o.get('methodId'))

    def write_ru_bdirect_overkings_dto_craft_BonusRecipe(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('bonusId')):
            raise ValueError('new SerialException("Non-null constraint violation: BonusRecipe#bonusId")')
        b.writeLong(o.get('bonusId'))
        if o.get('fixedStats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BonusRecipe#fixedStats")')
        b.writeInt(len(o.get('fixedStats') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('fixedStats') or []):
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('fixedStats')[_loc3_],b)
            _loc3_ += 1
        if o.get('materials') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BonusRecipe#materials")')
        b.writeInt(len(o.get('materials') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('materials') or []):
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('materials')[_loc3_],b)
            _loc3_ += 1
        if o.get('variableStats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BonusRecipe#variableStats")')
        b.writeInt(len(o.get('variableStats') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('variableStats') or []):
            self.write_ru_bdirect_overkings_dto_stats_StatVariation(o.get('variableStats')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_craft_CraftResult(self, o, b):
        b.writeInt(o.get('craftPoints'))
        b.writeByte((1 if o.get('discoveredNewRecipe') else 0))
        b.writeInt(o.get('newProfessionLevel'))
        b.writeLong(o.get('replyTimestamp'))
        b.writeByte((1 if o.get('success') else 0))

    def write_ru_bdirect_overkings_dto_craft_DisassemblableConfig(self, o, b):
        _loc3_ = 0
        if o.get('items') == None:
            raise ValueError('new SerialException("Non-null constraint violation: DisassemblableConfig#items")')
        b.writeInt(len(o.get('items') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('items') or []):
            self.write_ru_bdirect_overkings_dto_craft_DisassemblableItem(o.get('items')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_craft_DisassemblableItem(self, o, b):
        if isnan_(o.get('disassembleCost')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('disassembleCost'))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: DisassemblableItem#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('minimalSkill'))
        b.writeInt(o.get('professionSkill'))

    def write_ru_bdirect_overkings_dto_craft_DisassembleResult(self, o, b):
        b.writeInt(o.get('craftPoints'))
        if not o.get('gainedItems'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantities(o.get('gainedItems'),b)
        if not o.get('mailedItems'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantities(o.get('mailedItems'),b)

    def write_ru_bdirect_overkings_dto_craft_Recipe(self, o, b):
        _loc3_ = 0
        if o.get('bonusRecipes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: Recipe#bonusRecipes")')
        b.writeInt(len(o.get('bonusRecipes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('bonusRecipes') or []):
            self.write_ru_bdirect_overkings_dto_craft_BonusRecipe(o.get('bonusRecipes')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('craftPoints'))
        b.writeByte((1 if o.get('isLearned') else 0))
        b.writeByte((1 if o.get('isOneTime') else 0))
        if isnan_(o.get('itemPrototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: Recipe#itemPrototypeId")')
        b.writeLong(o.get('itemPrototypeId'))
        if o.get('materials') == None:
            raise ValueError('new SerialException("Non-null constraint violation: Recipe#materials")')
        b.writeInt(len(o.get('materials') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('materials') or []):
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('materials')[_loc3_],b)
            _loc3_ += 1
        b.writeByte((1 if o.get('mayIncreaseSkill') else 0))
        b.writeInt(o.get('skillLevel'))

    def write_ru_bdirect_overkings_dto_craft_RecipesPage(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        if o.get('recipes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RecipesPage#recipes")')
        b.writeInt(len(o.get('recipes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('recipes') or []):
            self.write_ru_bdirect_overkings_dto_craft_Recipe(o.get('recipes')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeCategory(self, o, b):
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeCategory#id")')
        b.writeLong(o.get('id'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeCategory#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeInstantOrderResult(self, o, b):
        if isnan_(o.get('price')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('price'))
        if isnan_(o.get('quantity')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('quantity'))
        if isnan_(o.get('shopPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('shopPrice'))
        b.writeByte((1 if o.get('success') else 0))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDto(self, o, b):
        if isnan_(o.get('bestSellPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('bestSellPrice'))
        if isnan_(o.get('lastDealPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('lastDealPrice'))
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeItemSummaryDto#prototypeId")')
        b.writeLong(o.get('prototypeId'))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDtosPage(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('pageSize'))
        if o.get('summaries') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeItemSummaryDtosPage#summaries")')
        b.writeInt(len(o.get('summaries') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('summaries') or []):
            self.write_ru_bdirect_overkings_dto_exchange_ExchangeItemSummaryDto(o.get('summaries')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeOrderBook(self, o, b):
        _loc3_ = 0
        if o.get('buyEntries') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeOrderBook#buyEntries")')
        b.writeInt(len(o.get('buyEntries') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('buyEntries') or []):
            self.write_ru_bdirect_overkings_dto_exchange_ExchangeOrderBookEntry(o.get('buyEntries')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('lastDealPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('lastDealPrice'))
        if o.get('sellEntries') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeOrderBook#sellEntries")')
        b.writeInt(len(o.get('sellEntries') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('sellEntries') or []):
            self.write_ru_bdirect_overkings_dto_exchange_ExchangeOrderBookEntry(o.get('sellEntries')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('version'))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeOrderBookEntry(self, o, b):
        b.writeLong(o.get('price'))
        b.writeInt(o.get('quantity'))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeOrderDto(self, o, b):
        b.writeInt(o.get('availableQuantity'))
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeOrderDto#id")')
        b.writeLong(o.get('id'))
        if isnan_(o.get('millisTillExpiration')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('millisTillExpiration'))
        b.writeLong(o.get('price'))
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeOrderDto#prototypeId")')
        b.writeLong(o.get('prototypeId'))
        b.writeInt(o.get('totalQuantity'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeOrderDto#type")')
        b.writeByte(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeOrderDtosPage(self, o, b):
        _loc3_ = 0
        if o.get('orders') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ExchangeOrderDtosPage#orders")')
        b.writeInt(len(o.get('orders') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('orders') or []):
            self.write_ru_bdirect_overkings_dto_exchange_ExchangeOrderDto(o.get('orders')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('pageId'))
        b.writeInt(o.get('pageSize'))
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeOrderPrice(self, o, b):
        if isnan_(o.get('price')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('price'))
        if isnan_(o.get('quantity')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('quantity'))
        if isnan_(o.get('shopPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('shopPrice'))

    def write_ru_bdirect_overkings_dto_fort_CastleFortLevel(self, o, b):
        _loc3_ = 0
        if o.get('gatesBonus') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleFortLevel#gatesBonus")')
        b.writeInt(len(o.get('gatesBonus') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('gatesBonus') or []):
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('gatesBonus')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('level'))
        if o.get('membersBonus') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleFortLevel#membersBonus")')
        b.writeInt(len(o.get('membersBonus') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('membersBonus') or []):
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('membersBonus')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_fort_CastleFortState(self, o, b):
        _loc3_ = 0
        if not o.get('actingGuardLevel'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_fort_CastleGuardLevel(o.get('actingGuardLevel'),b)
        if o.get('bankState') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleFortState#bankState")')
        b.writeInt(len(o.get('bankState') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('bankState') or []):
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('bankState')[_loc3_],b)
            _loc3_ += 1
        if o.get('currentGuardLevel') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleFortState#currentGuardLevel")')
        self.write_ru_bdirect_overkings_dto_fort_CastleGuardLevel(o.get('currentGuardLevel'),b)
        if o.get('currentLevel') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleFortState#currentLevel")')
        self.write_ru_bdirect_overkings_dto_fort_CastleFortLevel(o.get('currentLevel'),b)
        b.writeByte((1 if o.get('guardEnabled') else 0))
        b.writeInt(o.get('maxLevel'))
        if not o.get('nextGuardLevel'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_fort_CastleGuardLevel(o.get('nextGuardLevel'),b)
        if not o.get('nextGuardLevelPrice'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('nextGuardLevelPrice') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('nextGuardLevelPrice') or []):
                self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('nextGuardLevelPrice')[_loc3_],b)
                _loc3_ += 1
        if not o.get('nextLevel'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_fort_CastleFortLevel(o.get('nextLevel'),b)
        if not o.get('nextLevelPrice'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('nextLevelPrice') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('nextLevelPrice') or []):
                self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('nextLevelPrice')[_loc3_],b)
                _loc3_ += 1
        if o.get('resourcePoints') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleFortState#resourcePoints")')
        b.writeInt(len(o.get('resourcePoints') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('resourcePoints') or []):
            self.write_ru_bdirect_overkings_dto_fort_ResourcePointState(o.get('resourcePoints')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_fort_CastleGuardLevel(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('count'))
        b.writeInt(o.get('level'))
        b.writeDouble(o.get('power'))
        if o.get('upkeep') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CastleGuardLevel#upkeep")')
        b.writeInt(len(o.get('upkeep') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('upkeep') or []):
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('upkeep')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_fort_ResourcePointLevel(self, o, b):
        _loc3_ = 0
        if o.get('characterBonus') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointLevel#characterBonus")')
        b.writeInt(len(o.get('characterBonus') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('characterBonus') or []):
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('characterBonus')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('level'))
        if o.get('production') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointLevel#production")')
        b.writeInt(len(o.get('production') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('production') or []):
            self.write_ru_bdirect_overkings_dto_fort_ResourceQuantity(o.get('production')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_fort_ResourcePointState(self, o, b):
        _loc3_ = 0
        b.writeByte((1 if o.get('captured') else 0))
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointState#id")')
        b.writeLong(o.get('id'))
        if o.get('kind') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointState#kind")')
        b.writeInt(eid(o.get('kind')))
        b.writeInt(o.get('level'))
        if not o.get('levels'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('levels') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('levels') or []):
                self.write_ru_bdirect_overkings_dto_fort_ResourcePointLevel(o.get('levels')[_loc3_],b)
                _loc3_ += 1
        b.writeInt(o.get('maxLevel'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ResourcePointState#name")')
        b.writeString(o.get('name'))
        if not o.get('nextLevelPrice'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('nextLevelPrice') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('nextLevelPrice') or []):
                self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('nextLevelPrice')[_loc3_],b)
                _loc3_ += 1
        if not o.get('productivities'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('productivities') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('productivities') or []):
                self.write_ru_bdirect_overkings_dto_fort_ResourceProductivity(o.get('productivities')[_loc3_],b)
                _loc3_ += 1

    def write_ru_bdirect_overkings_dto_fort_ResourceProductivity(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('level'))
        b.writeInt(o.get('maxLevel'))
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: ResourceProductivity#prototypeId")')
        b.writeLong(o.get('prototypeId'))
        b.writeDouble(o.get('quantity'))
        if not o.get('upgradePrice'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('upgradePrice') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('upgradePrice') or []):
                self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('upgradePrice')[_loc3_],b)
                _loc3_ += 1

    def write_ru_bdirect_overkings_dto_fort_ResourceQuantity(self, o, b):
        b.writeDouble(o.get('amount'))
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: ResourceQuantity#prototypeId")')
        b.writeLong(o.get('prototypeId'))

    def write_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionDto(self, o, b):
        _loc3_ = 0
        if o.get('restrictedGroups') == None:
            raise ValueError('new SerialException("Non-null constraint violation: InteractionsRestrictionDto#restrictedGroups")')
        b.writeInt(len(o.get('restrictedGroups') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('restrictedGroups') or []):
            b.writeInt(eid(o.get('restrictedGroups')[_loc3_]))
            _loc3_ += 1
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: InteractionsRestrictionDto#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_items_AbstractItemPrototype(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('assumedCharPower'))
        b.writeByte((1 if o.get('bonusable') else 0))
        b.writeInt(o.get('charClassMask'))
        b.writeByte((1 if o.get('forExchange') else 0))
        if not o.get('handItemType'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('handItemType')))
        b.writeLong(o.get('iconId'))
        if isnan_(o.get('itemSetId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('itemSetId'))
        b.writeInt(o.get('maxDurability'))
        b.writeInt(o.get('maxInStack'))
        if isnan_(o.get('maxLevel')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('maxLevel'))
        if isnan_(o.get('miniIconId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('miniIconId'))
        if isnan_(o.get('minimalClanLevel')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('minimalClanLevel'))
        b.writeInt(o.get('minimalLevel'))
        if isnan_(o.get('minimalRank')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('minimalRank'))
        b.writeLong(o.get('prototypeId'))
        if o.get('rarity') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractItemPrototype#rarity")')
        b.writeInt(eid(o.get('rarity')))
        if isnan_(o.get('requiredForProfessionsMask')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('requiredForProfessionsMask'))
        b.writeByte((1 if o.get('requiresReceipt') else 0))
        if isnan_(o.get('sellStatusPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeDouble(o.get('sellStatusPrice'))
        if o.get('slotType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractItemPrototype#slotType")')
        b.writeInt(eid(o.get('slotType')))
        if o.get('statOp') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractItemPrototype#statOp")')
        self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('statOp'),b)
        if o.get('tier') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractItemPrototype#tier")')
        b.writeInt(eid(o.get('tier')))
        if not o.get('unlockServices'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('unlockServices') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('unlockServices') or []):
                self.write_ru_bdirect_overkings_dto_services_ServiceDescription(o.get('unlockServices')[_loc3_],b)
                _loc3_ += 1

    def write_ru_bdirect_overkings_dto_items_BaggedItem(self, o, b):
        _loc3_ = 0
        b.writeLong(o.get('bagId'))
        b.writeInt(o.get('bagOrder'))
        if isnan_(o.get('childContainerId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('childContainerId'))
        b.writeInt(o.get('count'))
        b.writeLong(o.get('creationTime'))
        b.writeInt(o.get('durability'))
        if not o.get('itemBonusInstances'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemBonusInstances') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemBonusInstances') or []):
                self.write_ru_bdirect_overkings_dto_stats_ItemBonusInstance(o.get('itemBonusInstances')[_loc3_],b)
                _loc3_ += 1
        if not o.get('itemBonuses'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemBonuses') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemBonuses') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemBonus(o.get('itemBonuses')[_loc3_],b)
                _loc3_ += 1
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('minLevel'))
        b.writeLong(o.get('prototypeId'))
        if not o.get('stats'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('stats'),b)

    def write_ru_bdirect_overkings_dto_items_ContainerDiff(self, o, b):
        _loc3_ = 0
        b.writeLong(o.get('capacity'))
        if o.get('changedSlots') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ContainerDiff#changedSlots")')
        b.writeInt(len(o.get('changedSlots') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('changedSlots') or []):
            self.write_ru_bdirect_overkings_dto_items_BaggedItem(o.get('changedSlots')[_loc3_],b)
            _loc3_ += 1
        if o.get('clearedSlots') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ContainerDiff#clearedSlots")')
        b.writeInt(len(o.get('clearedSlots') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('clearedSlots') or []):
            b.writeInt(o.get('clearedSlots')[_loc3_])
            _loc3_ += 1
        b.writeLong(o.get('containerId'))

    def write_ru_bdirect_overkings_dto_items_ContainersDiff(self, o, b):
        _loc3_ = 0
        if o.get('containers') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ContainersDiff#containers")')
        b.writeInt(len(o.get('containers') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('containers') or []):
            self.write_ru_bdirect_overkings_dto_items_ContainerDiff(o.get('containers')[_loc3_],b)
            _loc3_ += 1
        if o.get('deleted') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ContainersDiff#deleted")')
        b.writeInt(len(o.get('deleted') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('deleted') or []):
            b.writeLong(o.get('deleted')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_items_InventoryState(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('abilitiesBagsContainerId')):
            raise ValueError('new SerialException("Non-null constraint violation: InventoryState#abilitiesBagsContainerId")')
        b.writeLong(o.get('abilitiesBagsContainerId'))
        b.writeLong(o.get('bagsContainerId'))
        if o.get('containers') == None:
            raise ValueError('new SerialException("Non-null constraint violation: InventoryState#containers")')
        b.writeInt(len(o.get('containers') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('containers') or []):
            self.write_ru_bdirect_overkings_dto_items_ContainerDiff(o.get('containers')[_loc3_],b)
            _loc3_ += 1
        b.writeLong(o.get('equipmentContainerId'))

    def write_ru_bdirect_overkings_dto_items_ItemBonus(self, o, b):
        b.writeByte((1 if o.get('positive') else 0))
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemBonus#stats")')
        self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('stats'),b)

    def write_ru_bdirect_overkings_dto_items_ItemEssential(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('count'))
        b.writeInt(o.get('durability'))
        if not o.get('itemBonusInstances'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemBonusInstances') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemBonusInstances') or []):
                self.write_ru_bdirect_overkings_dto_stats_ItemBonusInstance(o.get('itemBonusInstances')[_loc3_],b)
                _loc3_ += 1
        if not o.get('itemBonuses'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemBonuses') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemBonuses') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemBonus(o.get('itemBonuses')[_loc3_],b)
                _loc3_ += 1
        b.writeInt(o.get('minLevel'))
        b.writeLong(o.get('prototypeId'))
        if not o.get('stats'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('stats'),b)

    def write_ru_bdirect_overkings_dto_items_ItemInstance(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('count'))
        b.writeLong(o.get('creationTime'))
        b.writeInt(o.get('durability'))
        if not o.get('itemBonusInstances'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemBonusInstances') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemBonusInstances') or []):
                self.write_ru_bdirect_overkings_dto_stats_ItemBonusInstance(o.get('itemBonusInstances')[_loc3_],b)
                _loc3_ += 1
        if not o.get('itemBonuses'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemBonuses') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemBonuses') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemBonus(o.get('itemBonuses')[_loc3_],b)
                _loc3_ += 1
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('minLevel'))
        b.writeLong(o.get('prototypeId'))
        if not o.get('stats'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('stats'),b)

    def write_ru_bdirect_overkings_dto_items_ItemPrototype(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('assumedCharPower'))
        b.writeByte((1 if o.get('bonusable') else 0))
        b.writeInt(o.get('charClassMask'))
        b.writeByte((1 if o.get('deleted') else 0))
        if not o.get('desc'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('desc'))
        if isnan_(o.get('descImage')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('descImage'))
        b.writeByte((1 if o.get('forExchange') else 0))
        if not o.get('handItemType'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('handItemType')))
        b.writeLong(o.get('iconId'))
        if isnan_(o.get('itemSetId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('itemSetId'))
        b.writeInt(o.get('maxDurability'))
        b.writeInt(o.get('maxInStack'))
        if isnan_(o.get('maxLevel')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('maxLevel'))
        if isnan_(o.get('miniIconId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('miniIconId'))
        if isnan_(o.get('minimalClanLevel')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('minimalClanLevel'))
        b.writeInt(o.get('minimalLevel'))
        if isnan_(o.get('minimalRank')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('minimalRank'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemPrototype#name")')
        b.writeString(o.get('name'))
        b.writeLong(o.get('prototypeId'))
        if o.get('rarity') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemPrototype#rarity")')
        b.writeInt(eid(o.get('rarity')))
        if isnan_(o.get('requiredForProfessionsMask')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('requiredForProfessionsMask'))
        b.writeByte((1 if o.get('requiresReceipt') else 0))
        b.writeDouble(o.get('sellPrice'))
        if isnan_(o.get('sellStatusPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeDouble(o.get('sellStatusPrice'))
        if o.get('slotType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemPrototype#slotType")')
        b.writeInt(eid(o.get('slotType')))
        if o.get('statOp') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemPrototype#statOp")')
        self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('statOp'),b)
        if o.get('tier') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemPrototype#tier")')
        b.writeInt(eid(o.get('tier')))
        if not o.get('unlockServices'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('unlockServices') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('unlockServices') or []):
                self.write_ru_bdirect_overkings_dto_services_ServiceDescription(o.get('unlockServices')[_loc3_],b)
                _loc3_ += 1

    def write_ru_bdirect_overkings_dto_items_ItemSet(self, o, b):
        _loc3_ = 0
        if not o.get('bonuses'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('bonuses') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('bonuses') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemSetBonus(o.get('bonuses')[_loc3_],b)
                _loc3_ += 1
        b.writeInt(o.get('charClassMask'))
        b.writeLong(o.get('id'))
        if o.get('itemPrototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemSet#itemPrototypeIds")')
        b.writeInt(len(o.get('itemPrototypeIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('itemPrototypeIds') or []):
            b.writeLong(o.get('itemPrototypeIds')[_loc3_])
            _loc3_ += 1
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemSet#name")')
        b.writeString(o.get('name'))
        if not o.get('rarity'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('rarity')))

    def write_ru_bdirect_overkings_dto_items_ItemSetBonus(self, o, b):
        b.writeInt(o.get('quantity'))
        if isnan_(o.get('rank')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('rank'))
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemSetBonus#stats")')
        self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('stats'),b)

    def write_ru_bdirect_overkings_dto_items_ItemSetGroup(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('id')):
            raise ValueError('new SerialException("Non-null constraint violation: ItemSetGroup#id")')
        b.writeLong(o.get('id'))
        if o.get('itemSetIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemSetGroup#itemSetIds")')
        b.writeInt(len(o.get('itemSetIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('itemSetIds') or []):
            b.writeLong(o.get('itemSetIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('level'))
        if o.get('rarity') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ItemSetGroup#rarity")')
        b.writeInt(eid(o.get('rarity')))

    def write_ru_bdirect_overkings_dto_items_PrototypeQuantities(self, o, b):
        _loc3_ = 0
        if o.get('value') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PrototypeQuantities#value")')
        b.writeInt(len(o.get('value') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('value') or []):
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('value')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_items_PrototypeQuantity(self, o, b):
        if isnan_(o.get('prototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: PrototypeQuantity#prototypeId")')
        b.writeLong(o.get('prototypeId'))
        b.writeInt(o.get('quantity'))

    def write_ru_bdirect_overkings_dto_items_SharpenPrice(self, o, b):
        b.writeInt(o.get('currentLevel'))
        if o.get('diamonds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SharpenPrice#diamonds")')
        self.write_ru_bdirect_overkings_dto_shop_ShopPrice(o.get('diamonds'),b)
        if o.get('platinum') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SharpenPrice#platinum")')
        self.write_ru_bdirect_overkings_dto_shop_ShopPrice(o.get('platinum'),b)
        b.writeLong(o.get('validUntil'))

    def write_ru_bdirect_overkings_dto_levelup_ImmolateBuff(self, o, b):
        b.writeLong(o.get('id'))
        b.writeInt(o.get('rangeIndex'))
        b.writeDouble(o.get('rangePercent'))

    def write_ru_bdirect_overkings_dto_levelup_ImmolateBuffConfig(self, o, b):
        _loc3_ = 0
        if o.get('actionTimes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolateBuffConfig#actionTimes")')
        b.writeInt(len(o.get('actionTimes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('actionTimes') or []):
            b.writeLong(o.get('actionTimes')[_loc3_])
            _loc3_ += 1
        b.writeLong(o.get('id'))
        if o.get('statKey') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolateBuffConfig#statKey")')
        self.write_ru_bdirect_overkings_dto_stats_StatKey(o.get('statKey'),b)
        if o.get('statVariations') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolateBuffConfig#statVariations")')
        b.writeInt(len(o.get('statVariations') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('statVariations') or []):
            self.write_ru_bdirect_overkings_dto_stats_StatVariation(o.get('statVariations')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_levelup_ImmolateItemsGroup(self, o, b):
        b.writeLong(o.get('iconId'))
        b.writeLong(o.get('id'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolateItemsGroup#name")')
        b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_levelup_ImmolationConfig(self, o, b):
        _loc3_ = 0
        if o.get('buffs') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolationConfig#buffs")')
        b.writeInt(len(o.get('buffs') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('buffs') or []):
            self.write_ru_bdirect_overkings_dto_levelup_ImmolateBuffConfig(o.get('buffs')[_loc3_],b)
            _loc3_ += 1
        if o.get('itemGroups') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolationConfig#itemGroups")')
        b.writeInt(len(o.get('itemGroups') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('itemGroups') or []):
            self.write_ru_bdirect_overkings_dto_levelup_ImmolateItemsGroup(o.get('itemGroups')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_levelup_ImmolationItemsConfig(self, o, b):
        _loc3_ = 0
        if o.get('immolatablePrototypes') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolationItemsConfig#immolatablePrototypes")')
        b.writeInt(len(o.get('immolatablePrototypes') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('immolatablePrototypes') or []):
            b.writeLong(o.get('immolatablePrototypes')[_loc3_])
            _loc3_ += 1
        if o.get('immolationConfig') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolationItemsConfig#immolationConfig")')
        self.write_ru_bdirect_overkings_dto_levelup_ImmolationConfig(o.get('immolationConfig'),b)

    def write_ru_bdirect_overkings_dto_levelup_ImmolationRequest(self, o, b):
        b.writeLong(o.get('activeBagId'))
        if isnan_(o.get('id')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('id'))
        b.writeInt(o.get('mode'))

    def write_ru_bdirect_overkings_dto_levelup_ImmolationResult(self, o, b):
        if isnan_(o.get('buffDuration')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('buffDuration'))
        if isnan_(o.get('experienceGain')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('experienceGain'))
        if not o.get('gainedItems'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantities(o.get('gainedItems'),b)
        if not o.get('mailedItems'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantities(o.get('mailedItems'),b)
        if not o.get('receivedBuff'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('receivedBuff'),b)

    def write_ru_bdirect_overkings_dto_levelup_ImmolationState(self, o, b):
        _loc3_ = 0
        if o.get('availableGroups') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolationState#availableGroups")')
        b.writeInt(len(o.get('availableGroups') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('availableGroups') or []):
            b.writeLong(o.get('availableGroups')[_loc3_])
            _loc3_ += 1
        if o.get('buffs') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ImmolationState#buffs")')
        b.writeInt(len(o.get('buffs') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('buffs') or []):
            self.write_ru_bdirect_overkings_dto_levelup_ImmolateBuff(o.get('buffs')[_loc3_],b)
            _loc3_ += 1
        if isnan_(o.get('experienceGainPercent')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('experienceGainPercent'))

    def write_ru_bdirect_overkings_dto_levelup_LevelUpInfo(self, o, b):
        if isnan_(o.get('diamondPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('diamondPrice'))
        if isnan_(o.get('platinumPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('platinumPrice'))
        if isnan_(o.get('requiredPercent')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('requiredPercent'))

    def write_ru_bdirect_overkings_dto_mail_MailMessage(self, o, b):
        if o.get('body') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MailMessage#body")')
        self.write(o.get('body'),b)
        if not o.get('container'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_ContainerDiff(o.get('container'),b)
        b.writeInt(o.get('flags'))
        b.writeLong(o.get('id'))
        b.writeLong(o.get('money'))
        if isnan_(o.get('sourceCharId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('sourceCharId'))
        if not o.get('sourceName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('sourceName'))
        if o.get('sourceType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MailMessage#sourceType")')
        b.writeInt(eid(o.get('sourceType')))
        if o.get('subject') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MailMessage#subject")')
        self.write(o.get('subject'),b)
        b.writeLong(o.get('time'))

    def write_ru_bdirect_overkings_dto_mail_MailMessageLite(self, o, b):
        if not o.get('firstItem'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_ItemInstance(o.get('firstItem'),b)
        b.writeInt(o.get('flags'))
        b.writeLong(o.get('id'))
        b.writeLong(o.get('money'))
        if not o.get('sourceCharId'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('sourceCharId'),b)
        if not o.get('sourceName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('sourceName'))
        if o.get('sourceType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MailMessageLite#sourceType")')
        b.writeInt(eid(o.get('sourceType')))
        if o.get('subject') == None:
            raise ValueError('new SerialException("Non-null constraint violation: MailMessageLite#subject")')
        self.write(o.get('subject'),b)
        if isnan_(o.get('ttl')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('ttl'))

    def write_ru_bdirect_overkings_dto_pvp_AttackOfferDto(self, o, b):
        b.writeByte((1 if o.get('allowsGroup') else 0))
        if isnan_(o.get('attackerId')):
            raise ValueError('new SerialException("Non-null constraint violation: AttackOfferDto#attackerId")')
        b.writeLong(o.get('attackerId'))
        if isnan_(o.get('defenderId')):
            raise ValueError('new SerialException("Non-null constraint violation: AttackOfferDto#defenderId")')
        b.writeLong(o.get('defenderId'))
        if isnan_(o.get('offerId')):
            raise ValueError('new SerialException("Non-null constraint violation: AttackOfferDto#offerId")')
        b.writeLong(o.get('offerId'))

    def write_ru_bdirect_overkings_dto_pvp_AttackableCharacterDto(self, o, b):
        b.writeByte((1 if o.get('ambush') else 0))
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: AttackableCharacterDto#charId")')
        b.writeLong(o.get('charId'))
        if o.get('clazz') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackableCharacterDto#clazz")')
        b.writeInt(eid(o.get('clazz')))
        if o.get('info') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackableCharacterDto#info")')
        self.write_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo(o.get('info'),b)
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AttackableCharacterDto#name")')
        b.writeString(o.get('name'))
        b.writeByte((1 if o.get('providesRating') else 0))

    def write_ru_bdirect_overkings_dto_pvp_DefendLevelChangeDto(self, o, b):
        b.writeInt(o.get('currentMaxAttackerLevel'))
        b.writeInt(o.get('defenderLevel'))
        b.writeInt(o.get('maxAttackerLevel'))

    def write_ru_bdirect_overkings_dto_pvp_RegisterKillResult(self, o, b):
        b.writeByte((1 if o.get('registered') else 0))
        b.writeDouble(o.get('statusMultiplier'))

    def write_ru_bdirect_overkings_dto_quests_ProfessionSkillReward(self, o, b):
        b.writeInt(o.get('amount'))
        if o.get('profession') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ProfessionSkillReward#profession")')
        b.writeInt(eid(o.get('profession')))

    def write_ru_bdirect_overkings_dto_quests_QuestPrototype(self, o, b):
        _loc3_ = 0
        if o.get('brief') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestPrototype#brief")')
        b.writeString(o.get('brief'))
        if o.get('finishNPC') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestPrototype#finishNPC")')
        self.write_lmbrd_core_ServiceId(o.get('finishNPC'),b)
        b.writeLong(o.get('id'))
        if not o.get('location'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_advmap_LocationInfo(o.get('location'),b)
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestPrototype#name")')
        b.writeString(o.get('name'))
        if o.get('objectives') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestPrototype#objectives")')
        self.writeList(o.get('objectives'),b)
        if o.get('prerequisiteQuestIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestPrototype#prerequisiteQuestIds")')
        b.writeInt(len(o.get('prerequisiteQuestIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('prerequisiteQuestIds') or []):
            b.writeLong(o.get('prerequisiteQuestIds')[_loc3_])
            _loc3_ += 1
        if o.get('rewards') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestPrototype#rewards")')
        self.write_ru_bdirect_overkings_dto_quests_QuestRewards(o.get('rewards'),b)
        if o.get('startNPC') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestPrototype#startNPC")')
        self.write_lmbrd_core_ServiceId(o.get('startNPC'),b)
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestPrototype#type")')
        self.write_ru_bdirect_overkings_dto_quests_QuestType(o.get('type'),b)

    def write_ru_bdirect_overkings_dto_quests_QuestRewards(self, o, b):
        if isnan_(o.get('expirience')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('expirience'))
        if not o.get('item1'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('item1'),b)
        if not o.get('item2'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('item2'),b)
        if isnan_(o.get('money')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('money'))
        if not o.get('professionReward'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_quests_ProfessionSkillReward(o.get('professionReward'),b)

    def write_ru_bdirect_overkings_dto_quests_QuestType(self, o, b):
        b.writeByte((1 if o.get('elite') else 0))
        b.writeByte((1 if o.get('event') else 0))
        b.writeByte((1 if o.get('group') else 0))
        b.writeByte((1 if o.get('raid') else 0))
        b.writeByte((1 if o.get('repeatable') else 0))
        b.writeByte((1 if o.get('scenario') else 0))

    def write_ru_bdirect_overkings_dto_quests_QuestsListItem(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('acceptTime')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('acceptTime'))
        if o.get('availableAction') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestsListItem#availableAction")')
        b.writeInt(eid(o.get('availableAction')))
        if not o.get('objectives'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('objectives') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('objectives') or []):
                self.write_ru_bdirect_overkings_dto_quests_objectives_QuestObjectiveStatus(o.get('objectives')[_loc3_],b)
                _loc3_ += 1
        if o.get('questPrototype') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestsListItem#questPrototype")')
        self.write_ru_bdirect_overkings_dto_quests_QuestPrototype(o.get('questPrototype'),b)
        if isnan_(o.get('remainedTime')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('remainedTime'))
        if o.get('status') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestsListItem#status")')
        b.writeInt(eid(o.get('status')))

    def write_ru_bdirect_overkings_dto_quests_objectives_AbstractServiceQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractServiceQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractServiceQuestObjectivePrototype#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractServiceQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_CaptureCastleQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CaptureCastleQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CaptureCastleQuestObjectivePrototype#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CaptureCastleQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_CaptureResourcePointQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CaptureResourcePointQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CaptureResourcePointQuestObjectivePrototype#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CaptureResourcePointQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_CollectMoneyQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CollectMoneyQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CollectMoneyQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_CollectQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        b.writeLong(o.get('itemPrototypeId'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CollectQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if not o.get('rarity'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('rarity')))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CollectQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_CollectStatusQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CollectStatusQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CollectStatusQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_EnterServiceQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterServiceQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterServiceQuestObjectivePrototype#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: EnterServiceQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_GainStatusQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GainStatusQuestObjectivePrototype#locationIds")')
        b.writeInt(len(o.get('locationIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationIds') or []):
            b.writeLong(o.get('locationIds')[_loc3_])
            _loc3_ += 1
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GainStatusQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GainStatusQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_KillPlayerQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('battleKindMask'))
        if not o.get('charClass'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('charClass')))
        b.writeByte((1 if o.get('clanMember') else 0))
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        if isnan_(o.get('fixedLevel')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('fixedLevel'))
        if isnan_(o.get('fixedPvPLevel')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('fixedPvPLevel'))
        b.writeByte((1 if o.get('groupMember') else 0))
        b.writeLong(o.get('id'))
        if isnan_(o.get('locationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('locationId'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: KillPlayerQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if isnan_(o.get('regionId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('regionId'))
        b.writeByte((1 if o.get('sameLevel') else 0))
        b.writeByte((1 if o.get('samePvPLevel') else 0))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: KillPlayerQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_KillQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        if not o.get('difficultyLevel'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('difficultyLevel')))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: KillQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        if o.get('monsterName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: KillQuestObjectivePrototype#monsterName")')
        b.writeString(o.get('monsterName'))
        b.writeLong(o.get('monsterPrototypeId'))
        b.writeInt(o.get('quantity'))
        if not o.get('rarity'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('rarity')))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: KillQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_LinkSocialQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LinkSocialQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LinkSocialQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_PillageResourcePointQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PillageResourcePointQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PillageResourcePointQuestObjectivePrototype#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PillageResourcePointQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_QuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quests_objectives_QuestObjectiveStatus(self, o, b):
        b.writeInt(o.get('count'))
        b.writeLong(o.get('prototypeId'))

    def write_ru_bdirect_overkings_dto_quests_objectives_SkirmishQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('threshold'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishQuestObjectivePrototype#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_quests_objectives_TournamentParticipateQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeLong(o.get('id'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentParticipateQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentParticipateQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1
        b.writeByte((1 if o.get('teamTypeOne') else 0))
        b.writeByte((1 if o.get('teamTypeTwo') else 0))
        b.writeByte((1 if o.get('unfair') else 0))

    def write_ru_bdirect_overkings_dto_quests_objectives_TournamentQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeLong(o.get('id'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1
        b.writeByte((1 if o.get('teamTypeOne') else 0))
        b.writeByte((1 if o.get('teamTypeTwo') else 0))
        b.writeByte((1 if o.get('unfair') else 0))

    def write_ru_bdirect_overkings_dto_quests_objectives_TournamentReachRoundQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeLong(o.get('id'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReachRoundQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        b.writeInt(o.get('round'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReachRoundQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1
        b.writeByte((1 if o.get('teamTypeOne') else 0))
        b.writeByte((1 if o.get('teamTypeTwo') else 0))
        b.writeByte((1 if o.get('unfair') else 0))

    def write_ru_bdirect_overkings_dto_quests_objectives_TournamentStandingQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeLong(o.get('id'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentStandingQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentStandingQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1
        if o.get('standing') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentStandingQuestObjectivePrototype#standing")')
        b.writeByte(eid(o.get('standing')))
        b.writeByte((1 if o.get('teamTypeOne') else 0))
        b.writeByte((1 if o.get('teamTypeTwo') else 0))
        b.writeByte((1 if o.get('unfair') else 0))

    def write_ru_bdirect_overkings_dto_quests_objectives_TournamentWinRoundQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeLong(o.get('id'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentWinRoundQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        b.writeInt(o.get('quantity'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentWinRoundQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1
        b.writeByte((1 if o.get('teamTypeOne') else 0))
        b.writeByte((1 if o.get('teamTypeTwo') else 0))
        b.writeByte((1 if o.get('unfair') else 0))

    def write_ru_bdirect_overkings_dto_quests_objectives_UseQuestObjectivePrototype(self, o, b):
        _loc3_ = 0
        if not o.get('description'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('description'))
        if isnan_(o.get('descriptionLocationId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('descriptionLocationId'))
        b.writeLong(o.get('id'))
        if o.get('locationServiceIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UseQuestObjectivePrototype#locationServiceIds")')
        b.writeInt(len(o.get('locationServiceIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('locationServiceIds') or []):
            b.writeLong(o.get('locationServiceIds')[_loc3_])
            _loc3_ += 1
        if o.get('questObjectDescription') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UseQuestObjectivePrototype#questObjectDescription")')
        b.writeString(o.get('questObjectDescription'))
        b.writeLong(o.get('questObjectId'))
        if o.get('servicePointsIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: UseQuestObjectivePrototype#servicePointsIds")')
        b.writeInt(len(o.get('servicePointsIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('servicePointsIds') or []):
            self.write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(o.get('servicePointsIds')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig(self, o, b):
        b.writeInt(o.get('autoAbilityIndex'))
        if o.get('prototypeIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: QuickPanelConfig#prototypeIds")')
        self.writeMap(o.get('prototypeIds'),b)

    def write_ru_bdirect_overkings_dto_ratings_ArenaRatingEntry(self, o, b):
        if o.get('charClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ArenaRatingEntry#charClass")')
        b.writeInt(eid(o.get('charClass')))
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: ArenaRatingEntry#charId")')
        b.writeLong(o.get('charId'))
        if not o.get('clanName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('clanName'))
        b.writeInt(o.get('level'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ArenaRatingEntry#name")')
        b.writeString(o.get('name'))
        b.writeInt(o.get('rating'))
        if not o.get('reward'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_ratings_ArenaRewardDto(o.get('reward'),b)
        b.writeInt(o.get('standing'))

    def write_ru_bdirect_overkings_dto_ratings_ArenaRewardDto(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('index'))
        if o.get('items') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ArenaRewardDto#items")')
        b.writeInt(len(o.get('items') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('items') or []):
            self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('items')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('standing'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ArenaRewardDto#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_ratings_CharacterAchieveRatingEntry(self, o, b):
        if o.get('charClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterAchieveRatingEntry#charClass")')
        b.writeInt(eid(o.get('charClass')))
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: CharacterAchieveRatingEntry#charId")')
        b.writeLong(o.get('charId'))
        if not o.get('clanName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('clanName'))
        b.writeInt(o.get('level'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterAchieveRatingEntry#name")')
        b.writeString(o.get('name'))
        b.writeLong(o.get('rating'))
        b.writeInt(o.get('standing'))

    def write_ru_bdirect_overkings_dto_ratings_CharacterPvPRatingEntry(self, o, b):
        if o.get('charClass') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPvPRatingEntry#charClass")')
        b.writeInt(eid(o.get('charClass')))
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPvPRatingEntry#charId")')
        b.writeLong(o.get('charId'))
        if not o.get('clanName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('clanName'))
        b.writeInt(o.get('level'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterPvPRatingEntry#name")')
        b.writeString(o.get('name'))
        b.writeDouble(o.get('rating'))
        b.writeInt(o.get('standing'))

    def write_ru_bdirect_overkings_dto_ratings_CharacterTournamentRatingEntry(self, o, b):
        if not o.get('charClass'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('charClass')))
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterTournamentRatingEntry#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)
        if not o.get('clanName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('clanName'))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: CharacterTournamentRatingEntry#league")')
        b.writeByte(eid(o.get('league')))
        b.writeInt(o.get('level'))
        if not o.get('name'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('name'))
        b.writeInt(o.get('rating'))
        b.writeInt(o.get('standing'))

    def write_ru_bdirect_overkings_dto_ratings_ClanRatingEntry(self, o, b):
        if isnan_(o.get('clanId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClanRatingEntry#clanId")')
        b.writeLong(o.get('clanId'))
        if o.get('clanName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanRatingEntry#clanName")')
        b.writeString(o.get('clanName'))
        b.writeLong(o.get('rating'))
        b.writeInt(o.get('standing'))

    def write_ru_bdirect_overkings_dto_ratings_RatingQuery(self, o, b):
        _loc3_ = 0
        if not o.get('charClass'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('charClass')))
        if o.get('clanNamePart') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RatingQuery#clanNamePart")')
        b.writeString(o.get('clanNamePart'))
        b.writeInt(o.get('fromLevel'))
        if o.get('namePart') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RatingQuery#namePart")')
        b.writeString(o.get('namePart'))
        if o.get('sortFields') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RatingQuery#sortFields")')
        b.writeInt(len(o.get('sortFields') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('sortFields') or []):
            b.writeInt(eid(o.get('sortFields')[_loc3_]))
            _loc3_ += 1
        b.writeByte((1 if o.get('sortOrder') else 0))
        b.writeInt(o.get('toLevel'))

    def write_ru_bdirect_overkings_dto_relations_ClanRelationDto(self, o, b):
        if o.get('relatedClan') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanRelationDto#relatedClan")')
        self.write_ru_bdirect_overkings_dto_clans_PublicClanInfo(o.get('relatedClan'),b)
        if o.get('relationType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanRelationDto#relationType")')
        b.writeInt(eid(o.get('relationType')))

    def write_ru_bdirect_overkings_dto_relations_ClanRelations(self, o, b):
        _loc3_ = 0
        if o.get('incomingRelations') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanRelations#incomingRelations")')
        b.writeInt(len(o.get('incomingRelations') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('incomingRelations') or []):
            self.write_ru_bdirect_overkings_dto_relations_ClanRelationDto(o.get('incomingRelations')[_loc3_],b)
            _loc3_ += 1
        if o.get('relations') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClanRelations#relations")')
        b.writeInt(len(o.get('relations') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('relations') or []):
            self.write_ru_bdirect_overkings_dto_relations_ClanRelationDto(o.get('relations')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_relations_RelatedCharacter(self, o, b):
        if isnan_(o.get('charId')):
            raise ValueError('new SerialException("Non-null constraint violation: RelatedCharacter#charId")')
        b.writeLong(o.get('charId'))
        if o.get('clazz') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RelatedCharacter#clazz")')
        b.writeInt(eid(o.get('clazz')))
        if not o.get('info'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_chat_OnlineCharacterInfo(o.get('info'),b)
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RelatedCharacter#name")')
        b.writeString(o.get('name'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: RelatedCharacter#type")')
        b.writeInt(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_services_InstanceId(self, o, b):
        b.writeLong(o.get('id'))

    def write_ru_bdirect_overkings_dto_services_ServiceBindingPoint(self, o, b):
        b.writeInt(o.get('locationId'))
        if o.get('servicePoint') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceBindingPoint#servicePoint")')
        b.writeString(o.get('servicePoint'))

    def write_ru_bdirect_overkings_dto_services_ServiceDescription(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceDescription#name")')
        b.writeString(o.get('name'))
        if o.get('serviceType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceDescription#serviceType")')
        b.writeInt(eid(o.get('serviceType')))

    def write_ru_bdirect_overkings_dto_services_ServiceInfo(self, o, b):
        if isnan_(o.get('captchaLevel')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('captchaLevel'))
        if not o.get('hostInfo'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_b2b_HostInfo(o.get('hostInfo'),b)
        if o.get('serviceInstanceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceInfo#serviceInstanceId")')
        self.write_ru_bdirect_overkings_dto_services_ServiceInstanceId(o.get('serviceInstanceId'),b)

    def write_ru_bdirect_overkings_dto_services_ServiceInstanceDescription(self, o, b):
        if o.get('kind') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceInstanceDescription#kind")')
        b.writeInt(eid(o.get('kind')))
        if o.get('serviceInstanceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceInstanceDescription#serviceInstanceId")')
        self.write_ru_bdirect_overkings_dto_services_ServiceInstanceId(o.get('serviceInstanceId'),b)

    def write_ru_bdirect_overkings_dto_services_ServiceInstanceId(self, o, b):
        if o.get('instanceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceInstanceId#instanceId")')
        self.write_ru_bdirect_overkings_dto_services_InstanceId(o.get('instanceId'),b)
        if o.get('serviceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceInstanceId#serviceId")')
        self.write_lmbrd_core_ServiceId(o.get('serviceId'),b)

    def write_ru_bdirect_overkings_dto_services_ServiceLock(self, o, b):
        if o.get('difficulty') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ServiceLock#difficulty")')
        b.writeInt(eid(o.get('difficulty')))
        b.writeLong(o.get('unlock'))

    def write_ru_bdirect_overkings_dto_shop_BuyBackSlotDto(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('count'))
        if o.get('currency') == None:
            raise ValueError('new SerialException("Non-null constraint violation: BuyBackSlotDto#currency")')
        b.writeInt(eid(o.get('currency')))
        b.writeInt(o.get('durability'))
        if not o.get('itemBonusInstances'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemBonusInstances') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemBonusInstances') or []):
                self.write_ru_bdirect_overkings_dto_stats_ItemBonusInstance(o.get('itemBonusInstances')[_loc3_],b)
                _loc3_ += 1
        if not o.get('itemBonuses'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('itemBonuses') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('itemBonuses') or []):
                self.write_ru_bdirect_overkings_dto_items_ItemBonus(o.get('itemBonuses')[_loc3_],b)
                _loc3_ += 1
        b.writeLong(o.get('itemId'))
        b.writeInt(o.get('minLevel'))
        b.writeLong(o.get('price'))
        b.writeLong(o.get('prototypeId'))
        b.writeLong(o.get('sellTime'))
        if not o.get('stats'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_stats_StatOpContainer(o.get('stats'),b)

    def write_ru_bdirect_overkings_dto_shop_ShopInfo(self, o, b):
        _loc3_ = 0
        if o.get('charClasses') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ShopInfo#charClasses")')
        b.writeInt(len(o.get('charClasses') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('charClasses') or []):
            b.writeInt(eid(o.get('charClasses')[_loc3_]))
            _loc3_ += 1
        if o.get('levels') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ShopInfo#levels")')
        b.writeInt(len(o.get('levels') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('levels') or []):
            b.writeInt(o.get('levels')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_shop_ShopPrice(self, o, b):
        if o.get('currency') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ShopPrice#currency")')
        b.writeInt(eid(o.get('currency')))
        b.writeLong(o.get('value'))

    def write_ru_bdirect_overkings_dto_shop_ShopSlotDto(self, o, b):
        if o.get('currency') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ShopSlotDto#currency")')
        b.writeInt(eid(o.get('currency')))
        b.writeInt(o.get('defaultCount'))
        b.writeInt(o.get('durability'))
        if isnan_(o.get('outdatedPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeDouble(o.get('outdatedPrice'))
        b.writeDouble(o.get('price'))
        b.writeLong(o.get('prototypeId'))
        if isnan_(o.get('referencePlatinumPrice')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeDouble(o.get('referencePlatinumPrice'))
        if isnan_(o.get('slotId')):
            raise ValueError('new SerialException("Non-null constraint violation: ShopSlotDto#slotId")')
        b.writeInt(o.get('slotId'))

    def write_ru_bdirect_overkings_dto_shop_ShopSlotsSet(self, o, b):
        _loc3_ = 0
        if not o.get('currency'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('currency')))
        if isnan_(o.get('currencyPrototypeId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('currencyPrototypeId'))
        b.writeByte((1 if o.get('hidden') else 0))
        if not o.get('name'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('name'))
        if not o.get('shopCategory'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('shopCategory')))
        if o.get('slots') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ShopSlotsSet#slots")')
        b.writeInt(len(o.get('slots') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('slots') or []):
            self.write_ru_bdirect_overkings_dto_shop_ShopSlotDto(o.get('slots')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_site_AuthToken(self, o, b):
        b.writeLong(o.get('timestamp'))
        if o.get('token') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AuthToken#token")')
        b.writeString(o.get('token'))

    def write_ru_bdirect_overkings_dto_social_ServerSocialLink(self, o, b):
        if not o.get('data'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_social_SocialData(o.get('data'),b)
        b.writeByte((1 if o.get('enabled') else 0))
        b.writeByte((1 if o.get('linked') else 0))

    def write_ru_bdirect_overkings_dto_social_SocialData(self, o, b):
        if isnan_(o.get('age')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('age'))
        if not o.get('city'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('city'))
        if not o.get('firstName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('firstName'))
        if not o.get('imageId'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('imageId'))
        if o.get('sex') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SocialData#sex")')
        b.writeInt(eid(o.get('sex')))

    def write_ru_bdirect_overkings_dto_social_SocialLink(self, o, b):
        if not o.get('data'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_social_SocialData(o.get('data'),b)

    def write_ru_bdirect_overkings_dto_stats_ItemBonusInstance(self, o, b):
        b.writeLong(o.get('itemBonusId'))
        b.writeDouble(o.get('slotCoeff'))
        b.writeDouble(o.get('value'))

    def write_ru_bdirect_overkings_dto_stats_Stat(self, o, b):
        if o.get('key') == None:
            raise ValueError('new SerialException("Non-null constraint violation: Stat#key")')
        self.write_ru_bdirect_overkings_dto_stats_StatKey(o.get('key'),b)
        if o.get('op') == None:
            raise ValueError('new SerialException("Non-null constraint violation: Stat#op")')
        b.writeInt(eid(o.get('op')))
        b.writeLong(o.get('value'))

    def write_ru_bdirect_overkings_dto_stats_StatBase(self, o, b):
        if o.get('key') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatBase#key")')
        self.write_ru_bdirect_overkings_dto_stats_StatKey(o.get('key'),b)
        if o.get('op') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatBase#op")')
        b.writeInt(eid(o.get('op')))
        b.writeLong(o.get('value'))

    def write_ru_bdirect_overkings_dto_stats_StatKey(self, o, b):
        if o.get('statFirstName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatKey#statFirstName")')
        b.writeInt(eid(o.get('statFirstName')))
        if o.get('statSubName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatKey#statSubName")')
        b.writeInt(eid(o.get('statSubName')))

    def write_ru_bdirect_overkings_dto_stats_StatOpContainer(self, o, b):
        _loc3_ = 0
        if o.get('stats') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatOpContainer#stats")')
        b.writeInt(len(o.get('stats') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('stats') or []):
            self.write_ru_bdirect_overkings_dto_stats_Stat(o.get('stats')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_stats_StatVariation(self, o, b):
        if o.get('key') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatVariation#key")')
        self.write_ru_bdirect_overkings_dto_stats_StatKey(o.get('key'),b)
        b.writeLong(o.get('maxValue'))
        b.writeLong(o.get('minValue'))
        if o.get('op') == None:
            raise ValueError('new SerialException("Non-null constraint violation: StatVariation#op")')
        b.writeInt(eid(o.get('op')))

    def write_ru_bdirect_overkings_dto_stats_StatVariationInstance(self, o, b):
        b.writeDouble(o.get('slotCoeff'))
        b.writeLong(o.get('statVariationId'))
        b.writeDouble(o.get('statVariationValue'))

    def write_ru_bdirect_overkings_dto_system_ClientConfig(self, o, b):
        if o.get('data') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClientConfig#data")')
        self.writeByteArray(o.get('data'),b)
        if isnan_(o.get('typeId')):
            raise ValueError('new SerialException("Non-null constraint violation: ClientConfig#typeId")')
        b.writeInt(o.get('typeId'))

    def write_ru_bdirect_overkings_dto_system_ClientGameConfig(self, o, b):
        _loc3_ = 0
        if o.get('enabledLocationIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClientGameConfig#enabledLocationIds")')
        b.writeInt(len(o.get('enabledLocationIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('enabledLocationIds') or []):
            b.writeInt(o.get('enabledLocationIds')[_loc3_])
            _loc3_ += 1
        if o.get('exchangeCategories') == None:
            raise ValueError('new SerialException("Non-null constraint violation: ClientGameConfig#exchangeCategories")')
        b.writeInt(len(o.get('exchangeCategories') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('exchangeCategories') or []):
            self.write_ru_bdirect_overkings_dto_exchange_ExchangeCategory(o.get('exchangeCategories')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('maxSharpnessLevel'))
        b.writeByte((1 if o.get('profileGiftsEnabled') else 0))

    def write_ru_bdirect_overkings_dto_text_SimpleTextDto(self, o, b):
        if o.get('value') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SimpleTextDto#value")')
        b.writeString(o.get('value'))

    def write_ru_bdirect_overkings_dto_text_SkirmishRewardTextDto(self, o, b):
        _loc3_ = 0
        if o.get('achieves') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishRewardTextDto#achieves")')
        b.writeInt(len(o.get('achieves') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('achieves') or []):
            self.write_ru_bdirect_overkings_dto_arena_SkirmishAchieveDto(o.get('achieves')[_loc3_],b)
            _loc3_ += 1
        if o.get('context') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishRewardTextDto#context")')
        b.writeInt(len(o.get('context') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('context') or []):
            self.write_ru_bdirect_overkings_dto_text_TemplateTextDtoContextEntry(o.get('context')[_loc3_],b)
            _loc3_ += 1
        if o.get('templateResourceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishRewardTextDto#templateResourceId")')
        b.writeString(o.get('templateResourceId'))
        b.writeInt(o.get('winCount'))
        if o.get('winReward') == None:
            raise ValueError('new SerialException("Non-null constraint violation: SkirmishRewardTextDto#winReward")')
        b.writeInt(len(o.get('winReward') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('winReward') or []):
            self.write_ru_bdirect_overkings_dto_items_PrototypeQuantity(o.get('winReward')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_text_TemplateTextDto(self, o, b):
        _loc3_ = 0
        if o.get('context') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TemplateTextDto#context")')
        b.writeInt(len(o.get('context') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('context') or []):
            self.write_ru_bdirect_overkings_dto_text_TemplateTextDtoContextEntry(o.get('context')[_loc3_],b)
            _loc3_ += 1
        if o.get('templateResourceId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TemplateTextDto#templateResourceId")')
        b.writeString(o.get('templateResourceId'))

    def write_ru_bdirect_overkings_dto_text_TemplateTextDtoContextEntry(self, o, b):
        if o.get('key') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TemplateTextDtoContextEntry#key")')
        b.writeString(o.get('key'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TemplateTextDtoContextEntry#type")')
        b.writeInt(eid(o.get('type')))
        if o.get('value') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TemplateTextDtoContextEntry#value")')
        b.writeString(o.get('value'))

    def write_ru_bdirect_overkings_dto_text_TextDto(self, o, b):
        pass

    def write_ru_bdirect_overkings_dto_tournament_GlobalVotingId(self, o, b):
        if o.get('serverId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: GlobalVotingId#serverId")')
        self.write_ru_bdirect_overkings_dto_b2b_ServerId(o.get('serverId'),b)
        if isnan_(o.get('votingId')):
            raise ValueError('new SerialException("Non-null constraint violation: GlobalVotingId#votingId")')
        b.writeLong(o.get('votingId'))

    def write_ru_bdirect_overkings_dto_tournament_TournamentGame(self, o, b):
        b.writeByte((1 if o.get('autoResolve') else 0))
        if isnan_(o.get('gameId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentGame#gameId")')
        b.writeLong(o.get('gameId'))
        b.writeByte((1 if o.get('resolved') else 0))
        if o.get('team1') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentGame#team1")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentGameTeamState(o.get('team1'),b)
        b.writeByte((1 if o.get('team1won') else 0))
        if not o.get('team2'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_tournament_TournamentGameTeamState(o.get('team2'),b)

    def write_ru_bdirect_overkings_dto_tournament_TournamentGameId(self, o, b):
        if isnan_(o.get('gameId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentGameId#gameId")')
        b.writeLong(o.get('gameId'))
        if isnan_(o.get('roundId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentGameId#roundId")')
        b.writeInt(o.get('roundId'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentGameId#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_TournamentGameResult(self, o, b):
        b.writeByte((1 if o.get('autoResolve') else 0))
        if isnan_(o.get('gameId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentGameResult#gameId")')
        b.writeLong(o.get('gameId'))
        b.writeInt(o.get('team1score'))
        b.writeByte((1 if o.get('team1won') else 0))
        b.writeInt(o.get('team2score'))

    def write_ru_bdirect_overkings_dto_tournament_TournamentGameTeamState(self, o, b):
        _loc3_ = 0
        if o.get('charIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentGameTeamState#charIds")')
        b.writeInt(len(o.get('charIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('charIds') or []):
            self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charIds')[_loc3_],b)
            _loc3_ += 1
        if not o.get('name'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('name'))
        b.writeInt(o.get('score'))
        if isnan_(o.get('teamId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentGameTeamState#teamId")')
        b.writeLong(o.get('teamId'))

    def write_ru_bdirect_overkings_dto_tournament_TournamentJoinResult(self, o, b):
        b.writeLong(o.get('millisTillStart'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentJoinResult#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)

    def write_ru_bdirect_overkings_dto_tournament_TournamentLite(self, o, b):
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentLite#league")')
        b.writeByte(eid(o.get('league')))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentLite#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentLite#teamsType")')
        b.writeByte(eid(o.get('teamsType')))

    def write_ru_bdirect_overkings_dto_tournament_TournamentName(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentName#name")')
        b.writeString(o.get('name'))
        b.writeLong(o.get('startTime'))

    def write_ru_bdirect_overkings_dto_tournament_TournamentReminder(self, o, b):
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReminder#league")')
        b.writeByte(eid(o.get('league')))
        if isnan_(o.get('millisTillNextRound')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('millisTillNextRound'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReminder#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        if isnan_(o.get('nextRoundNo')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReminder#nextRoundNo")')
        b.writeInt(o.get('nextRoundNo'))
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReminder#teamsType")')
        b.writeByte(eid(o.get('teamsType')))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReminder#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_TournamentRound(self, o, b):
        _loc3_ = 0
        if o.get('loosers') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRound#loosers")')
        b.writeInt(len(o.get('loosers') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('loosers') or []):
            self.write_ru_bdirect_overkings_dto_tournament_TournamentGame(o.get('loosers')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('roundsCount'))
        if o.get('winners') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRound#winners")')
        b.writeInt(len(o.get('winners') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('winners') or []):
            self.write_ru_bdirect_overkings_dto_tournament_TournamentGame(o.get('winners')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_tournament_b2b_LooseCountGroup(self, o, b):
        _loc3_ = 0
        if o.get('charIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: LooseCountGroup#charIds")')
        b.writeInt(len(o.get('charIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('charIds') or []):
            self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charIds')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('looseCount'))

    def write_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterConfigDto(self, o, b):
        if o.get('character') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorCharacterConfigDto#character")')
        self.write_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterDto(o.get('character'),b)
        if o.get('config') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorCharacterConfigDto#config")')
        self.write_ru_bdirect_overkings_dto_tournament_config_JuniorConfigDto(o.get('config'),b)

    def write_ru_bdirect_overkings_dto_tournament_config_JuniorCharacterDto(self, o, b):
        _loc3_ = 0
        if o.get('autoUseItems') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorCharacterDto#autoUseItems")')
        b.writeInt(len(o.get('autoUseItems') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('autoUseItems') or []):
            b.writeLong(o.get('autoUseItems')[_loc3_])
            _loc3_ += 1
        if o.get('consumables') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorCharacterDto#consumables")')
        b.writeInt(len(o.get('consumables') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('consumables') or []):
            b.writeLong(o.get('consumables')[_loc3_])
            _loc3_ += 1
        if o.get('quickPanelConfig') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorCharacterDto#quickPanelConfig")')
        self.write_ru_bdirect_overkings_dto_quickpanel_QuickPanelConfig(o.get('quickPanelConfig'),b)

    def write_ru_bdirect_overkings_dto_tournament_config_JuniorConfigDto(self, o, b):
        _loc3_ = 0
        if o.get('autoUseItems') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorConfigDto#autoUseItems")')
        b.writeInt(len(o.get('autoUseItems') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('autoUseItems') or []):
            b.writeLong(o.get('autoUseItems')[_loc3_])
            _loc3_ += 1
        if o.get('bottles') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorConfigDto#bottles")')
        b.writeInt(len(o.get('bottles') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('bottles') or []):
            b.writeLong(o.get('bottles')[_loc3_])
            _loc3_ += 1
        if o.get('buyingAbilities') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorConfigDto#buyingAbilities")')
        b.writeInt(len(o.get('buyingAbilities') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('buyingAbilities') or []):
            b.writeLong(o.get('buyingAbilities')[_loc3_])
            _loc3_ += 1
        if o.get('consumables') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorConfigDto#consumables")')
        b.writeInt(len(o.get('consumables') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('consumables') or []):
            b.writeLong(o.get('consumables')[_loc3_])
            _loc3_ += 1
        if o.get('freeAbilities') == None:
            raise ValueError('new SerialException("Non-null constraint violation: JuniorConfigDto#freeAbilities")')
        b.writeInt(len(o.get('freeAbilities') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('freeAbilities') or []):
            b.writeLong(o.get('freeAbilities')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_tournament_info_AbstractTournamentInfo(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeLong(o.get('joiningFee'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractTournamentInfo#league")')
        b.writeByte(eid(o.get('league')))
        b.writeInt(o.get('maxLevel'))
        b.writeInt(o.get('maxRating'))
        b.writeInt(o.get('minLevel'))
        b.writeInt(o.get('minRating'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractTournamentInfo#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        if o.get('rewards') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractTournamentInfo#rewards")')
        b.writeInt(len(o.get('rewards') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('rewards') or []):
            self.write_ru_bdirect_overkings_dto_tournament_info_TournamentReward(o.get('rewards')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('teamsCount'))
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractTournamentInfo#teamsType")')
        b.writeByte(eid(o.get('teamsType')))

    def write_ru_bdirect_overkings_dto_tournament_info_FinishedTournamentInfo(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeByte((1 if o.get('isParticipant') else 0))
        b.writeLong(o.get('joiningFee'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: FinishedTournamentInfo#league")')
        b.writeByte(eid(o.get('league')))
        b.writeInt(o.get('maxLevel'))
        b.writeInt(o.get('maxRating'))
        b.writeInt(o.get('minLevel'))
        b.writeInt(o.get('minRating'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: FinishedTournamentInfo#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        if o.get('rewards') == None:
            raise ValueError('new SerialException("Non-null constraint violation: FinishedTournamentInfo#rewards")')
        b.writeInt(len(o.get('rewards') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('rewards') or []):
            self.write_ru_bdirect_overkings_dto_tournament_info_TournamentReward(o.get('rewards')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('roundsCount'))
        b.writeInt(o.get('teamsCount'))
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: FinishedTournamentInfo#teamsType")')
        b.writeByte(eid(o.get('teamsType')))

    def write_ru_bdirect_overkings_dto_tournament_info_OngoingTournamentInfo(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeLong(o.get('joiningFee'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OngoingTournamentInfo#league")')
        b.writeByte(eid(o.get('league')))
        if isnan_(o.get('looseCount')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('looseCount'))
        b.writeInt(o.get('maxLevel'))
        b.writeInt(o.get('maxRating'))
        b.writeInt(o.get('minLevel'))
        b.writeInt(o.get('minRating'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OngoingTournamentInfo#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        b.writeLong(o.get('nextRoundStartTime'))
        if o.get('rewards') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OngoingTournamentInfo#rewards")')
        b.writeInt(len(o.get('rewards') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('rewards') or []):
            self.write_ru_bdirect_overkings_dto_tournament_info_TournamentReward(o.get('rewards')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('roundsCount'))
        b.writeInt(o.get('teamsCount'))
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OngoingTournamentInfo#teamsType")')
        b.writeByte(eid(o.get('teamsType')))

    def write_ru_bdirect_overkings_dto_tournament_info_PreparingTournamentInfo(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('cooldownUntil')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('cooldownUntil'))
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeLong(o.get('joiningFee'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PreparingTournamentInfo#league")')
        b.writeByte(eid(o.get('league')))
        b.writeInt(o.get('maxLevel'))
        b.writeInt(o.get('maxRating'))
        b.writeInt(o.get('minLevel'))
        b.writeInt(o.get('minRating'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PreparingTournamentInfo#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        b.writeLong(o.get('nextRoundStartTime'))
        if o.get('rewards') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PreparingTournamentInfo#rewards")')
        b.writeInt(len(o.get('rewards') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('rewards') or []):
            self.write_ru_bdirect_overkings_dto_tournament_info_TournamentReward(o.get('rewards')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('teamsCount'))
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PreparingTournamentInfo#teamsType")')
        b.writeByte(eid(o.get('teamsType')))

    def write_ru_bdirect_overkings_dto_tournament_info_TournamentReward(self, o, b):
        _loc3_ = 0
        if o.get('mayBeTakenByCharIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReward#mayBeTakenByCharIds")')
        b.writeInt(len(o.get('mayBeTakenByCharIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('mayBeTakenByCharIds') or []):
            self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('mayBeTakenByCharIds')[_loc3_],b)
            _loc3_ += 1
        b.writeLong(o.get('money'))
        if o.get('options') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReward#options")')
        b.writeInt(len(o.get('options') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('options') or []):
            self.write_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOptions(o.get('options')[_loc3_],b)
            _loc3_ += 1
        if o.get('standing') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentReward#standing")')
        b.writeByte(eid(o.get('standing')))
        if not o.get('winnerTeam'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write_ru_bdirect_overkings_dto_tournament_team_TeamWithRewards(o.get('winnerTeam'),b)

    def write_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOption(self, o, b):
        if o.get('item') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRewardItemOption#item")')
        self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('item'),b)
        if isnan_(o.get('optionId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRewardItemOption#optionId")')
        b.writeLong(o.get('optionId'))

    def write_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOptions(self, o, b):
        _loc3_ = 0
        if o.get('options') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRewardItemOptions#options")')
        b.writeInt(len(o.get('options') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('options') or []):
            self.write_ru_bdirect_overkings_dto_tournament_info_TournamentRewardItemOption(o.get('options')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_tournament_info_TournamentRewardStatus(self, o, b):
        b.writeByte((1 if o.get('mayBeTaken') else 0))
        if o.get('standing') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRewardStatus#standing")')
        b.writeByte(eid(o.get('standing')))
        if o.get('winnerTeam') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRewardStatus#winnerTeam")')
        self.write_ru_bdirect_overkings_dto_tournament_team_TeamWithRewards(o.get('winnerTeam'),b)

    def write_ru_bdirect_overkings_dto_tournament_list_AbstractTournamentsListItem(self, o, b):
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractTournamentsListItem#league")')
        b.writeByte(eid(o.get('league')))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractTournamentsListItem#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        b.writeInt(o.get('teamsCount'))
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: AbstractTournamentsListItem#teamsType")')
        b.writeByte(eid(o.get('teamsType')))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractTournamentsListItem#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_list_FinishedTournamentListItem(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: FinishedTournamentListItem#league")')
        b.writeByte(eid(o.get('league')))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: FinishedTournamentListItem#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        if o.get('rewards') == None:
            raise ValueError('new SerialException("Non-null constraint violation: FinishedTournamentListItem#rewards")')
        b.writeInt(len(o.get('rewards') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('rewards') or []):
            self.write_ru_bdirect_overkings_dto_tournament_list_TournamentRewardLite(o.get('rewards')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('teamsCount'))
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: FinishedTournamentListItem#teamsType")')
        b.writeByte(eid(o.get('teamsType')))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: FinishedTournamentListItem#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_list_OngoingTournamentListItem(self, o, b):
        _loc3_ = 0
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OngoingTournamentListItem#league")')
        b.writeByte(eid(o.get('league')))
        if isnan_(o.get('looseCount')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(o.get('looseCount'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OngoingTournamentListItem#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        if o.get('rewards') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OngoingTournamentListItem#rewards")')
        b.writeInt(len(o.get('rewards') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('rewards') or []):
            self.write_ru_bdirect_overkings_dto_tournament_list_TournamentRewardLite(o.get('rewards')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('roundsCount'))
        b.writeInt(o.get('teamsCount'))
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: OngoingTournamentListItem#teamsType")')
        b.writeByte(eid(o.get('teamsType')))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: OngoingTournamentListItem#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_list_PreparingTournamentListItem(self, o, b):
        if isnan_(o.get('cooldownUntil')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('cooldownUntil'))
        if isnan_(o.get('factoryId')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('factoryId'))
        b.writeByte((1 if o.get('fair') else 0))
        b.writeLong(o.get('joiningFee'))
        b.writeByte((1 if o.get('junior') else 0))
        if o.get('league') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PreparingTournamentListItem#league")')
        b.writeByte(eid(o.get('league')))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PreparingTournamentListItem#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        b.writeInt(o.get('teamsCount'))
        if o.get('teamsType') == None:
            raise ValueError('new SerialException("Non-null constraint violation: PreparingTournamentListItem#teamsType")')
        b.writeByte(eid(o.get('teamsType')))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: PreparingTournamentListItem#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_list_TournamentRewardLite(self, o, b):
        _loc3_ = 0
        if o.get('mayBeTakenByCharIds') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRewardLite#mayBeTakenByCharIds")')
        b.writeInt(len(o.get('mayBeTakenByCharIds') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('mayBeTakenByCharIds') or []):
            self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('mayBeTakenByCharIds')[_loc3_],b)
            _loc3_ += 1
        if not o.get('memberIds'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(len(o.get('memberIds') or []))
            _loc3_ = 0
            while _loc3_ < len(o.get('memberIds') or []):
                self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('memberIds')[_loc3_],b)
                _loc3_ += 1
        if o.get('standing') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRewardLite#standing")')
        b.writeByte(eid(o.get('standing')))

    def write_ru_bdirect_overkings_dto_tournament_notify_AbstractTournamentRoundStartNotify(self, o, b):
        b.writeInt(o.get('nextRoundNo'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('timeTillNextRoundStart'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: AbstractTournamentRoundStartNotify#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_notify_TournamentAnnouncedNotify(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentAnnouncedNotify#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)

    def write_ru_bdirect_overkings_dto_tournament_notify_TournamentAutoWinNotify(self, o, b):
        b.writeInt(o.get('nextRoundNo'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('timeTillNextRoundStart'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentAutoWinNotify#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_notify_TournamentCooldownNotify(self, o, b):
        b.writeLong(o.get('cooldown'))

    def write_ru_bdirect_overkings_dto_tournament_notify_TournamentFinishNotify(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentFinishNotify#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentFinishNotify#tournamentId")')
        b.writeLong(o.get('tournamentId'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentFinishNotify#type")')
        b.writeByte(eid(o.get('type')))
        if o.get('winnerTeamName') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentFinishNotify#winnerTeamName")')
        b.writeString(o.get('winnerTeamName'))

    def write_ru_bdirect_overkings_dto_tournament_notify_TournamentLeaveNotify(self, o, b):
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentLeaveNotify#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        if not o.get('standing'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeByte(eid(o.get('standing')))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentLeaveNotify#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_notify_TournamentRatingChangedNotify(self, o, b):
        b.writeInt(o.get('newValue'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeInt(o.get('oldValue'))
        if o.get('type') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRatingChangedNotify#type")')
        b.writeByte(eid(o.get('type')))

    def write_ru_bdirect_overkings_dto_tournament_notify_TournamentRoundStartNotify(self, o, b):
        b.writeInt(o.get('nextRoundNo'))
        if isnan_(o.get('notifyTimestamp')):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeLong(o.get('notifyTimestamp'))
        b.writeLong(o.get('timeTillNextRoundStart'))
        if isnan_(o.get('tournamentId')):
            raise ValueError('new SerialException("Non-null constraint violation: TournamentRoundStartNotify#tournamentId")')
        b.writeLong(o.get('tournamentId'))

    def write_ru_bdirect_overkings_dto_tournament_notify_TournamentStartNotify(self, o, b):
        b.writeInt(o.get('minutesTillStart'))
        if o.get('name') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TournamentStartNotify#name")')
        self.write_ru_bdirect_overkings_dto_tournament_TournamentName(o.get('name'),b)

    def write_ru_bdirect_overkings_dto_tournament_team_TeamDto(self, o, b):
        _loc3_ = 0
        if o.get('participants') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TeamDto#participants")')
        b.writeInt(len(o.get('participants') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('participants') or []):
            self.write_ru_bdirect_overkings_dto_tournament_team_TeamParticipantDto(o.get('participants')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_tournament_team_TeamParticipantDto(self, o, b):
        if not o.get('charClass'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeInt(eid(o.get('charClass')))
        if o.get('charId') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TeamParticipantDto#charId")')
        self.write_ru_bdirect_overkings_dto_GlobalCharIdDto(o.get('charId'),b)
        if not o.get('clanName'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('clanName'))
        b.writeByte((1 if o.get('leader') else 0))
        b.writeInt(o.get('level'))
        if not o.get('name'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('name'))

    def write_ru_bdirect_overkings_dto_tournament_team_TeamParticipantWithReward(self, o, b):
        _loc3_ = 0
        if o.get('items') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TeamParticipantWithReward#items")')
        b.writeInt(len(o.get('items') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('items') or []):
            self.write_ru_bdirect_overkings_dto_items_ItemEssential(o.get('items')[_loc3_],b)
            _loc3_ += 1
        b.writeLong(o.get('money'))
        if o.get('participant') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TeamParticipantWithReward#participant")')
        self.write_ru_bdirect_overkings_dto_tournament_team_TeamParticipantDto(o.get('participant'),b)
        b.writeByte((1 if o.get('rewardReceived') else 0))

    def write_ru_bdirect_overkings_dto_tournament_team_TeamWithRewards(self, o, b):
        _loc3_ = 0
        if not o.get('name'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            b.writeString(o.get('name'))
        if o.get('participants') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TeamWithRewards#participants")')
        b.writeInt(len(o.get('participants') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('participants') or []):
            self.write_ru_bdirect_overkings_dto_tournament_team_TeamParticipantWithReward(o.get('participants')[_loc3_],b)
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_tournament_team_TeamsPage(self, o, b):
        _loc3_ = 0
        b.writeInt(o.get('pageSize'))
        if o.get('teams') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TeamsPage#teams")')
        b.writeInt(len(o.get('teams') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('teams') or []):
            self.write_ru_bdirect_overkings_dto_tournament_team_TeamDto(o.get('teams')[_loc3_],b)
            _loc3_ += 1
        b.writeInt(o.get('totalCount'))

    def write_ru_bdirect_overkings_dto_trade_TradeProposition(self, o, b):
        _loc3_ = 0
        b.writeLong(o.get('money'))
        if o.get('packedItems') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TradeProposition#packedItems")')
        b.writeInt(len(o.get('packedItems') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('packedItems') or []):
            self.write_ru_bdirect_overkings_dto_items_ItemInstance(o.get('packedItems')[_loc3_],b)
            _loc3_ += 1
        if o.get('positions') == None:
            raise ValueError('new SerialException("Non-null constraint violation: TradeProposition#positions")')
        b.writeInt(len(o.get('positions') or []))
        _loc3_ = 0
        while _loc3_ < len(o.get('positions') or []):
            b.writeInt(o.get('positions')[_loc3_])
            _loc3_ += 1

    def write_ru_bdirect_overkings_dto_tunnel_TunnelPacket(self, o, b):
        b.writeByte(o.get('command'))
        if not o.get('payLoad'):
            b.writeByte(0)
        else:
            b.writeByte(1)
            self.write(o.get('payLoad'),b)

    def write_ru_bdirect_overkings_dto_upgrade_ItemUpgradeInfo(self, o, b):
        b.writeInt(o.get('diamondPrice'))
        if isnan_(o.get('itemId')):
            raise ValueError('new SerialException("Non-null constraint violation: ItemUpgradeInfo#itemId")')
        b.writeLong(o.get('itemId'))
        b.writeLong(o.get('platinumPrice'))
        if isnan_(o.get('targetPrototypeId')):
            raise ValueError('new SerialException("Non-null constraint violation: ItemUpgradeInfo#targetPrototypeId")')
        b.writeLong(o.get('targetPrototypeId'))

    def write_lmbrd_zn_meta_InvocationType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_cmd_battlefield_DuelResult(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_cmd_battlefield_ability_RuneType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_cmd_error_CommandError(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_cmd_error_CommandErrorSubCode(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_cmd_itemizer_ContainersFamily(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_cmd_proposals_ProposalResponseType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_cmd_services_ClientTopNotifyType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_AccountSourceId(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_ClientType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_ClusterId(self, o, b):
        b.writeByte(o.get('id'))

    def write_ru_bdirect_overkings_dto_account_AccountPermission(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_account_AccountRole(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_admin_DampLevel(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_admin_DampReason(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_advmap_CastleLocation(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_advmap_CastleStatus(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_advmap_PortalType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_advmap_ResourcePointStatus(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_advmap_TeleportKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_arena_ArenaState(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_arena_SkirmishAchieveName(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_arena_SkirmishStatus(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_auction_AuctionLotBidStatus(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_auction_AuctionLotTime(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_auction_AuctionSearchScope(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_auction_AuctionSortField(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_BattleKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_BattlefieldGroundObjectType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_BattlefieldKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_BossPhaseKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_DifficultyActivatorKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_DifficultyLevel(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_FixedGeoObjectRole(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_LootingBet(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_MonsterKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_MonsterSkill(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_ProcActivationCause(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_UnitFocus(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_battlefield_UnitRelation(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_buffs_BuffGroupName(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_CharClass(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_CharacterOperation(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_HandItemType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_PatternType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_SlotType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_UniqueEventType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_VisualType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_VisualTypeEffect(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_achieve_AchieveGroupName(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_achieve_AchieveType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_achieve_ConcurrentAchieveName(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_achieve_ProgressAchieveName(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_events_CharEventType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_events_CrisisEventType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chars_events_ShopCategory(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chat_ChannelType2(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chat_JoinChannelResult(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_chat_SendMessageResult(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_clans_ClanAwardName(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_clans_ClanPermission(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_clans_ClanRoleType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_config_CapitalConfiguration(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeOrderDuration(self, o, b):
        b.writeByte(o.get('id'))

    def write_ru_bdirect_overkings_dto_exchange_ExchangeOrderType(self, o, b):
        b.writeByte(o.get('id'))

    def write_ru_bdirect_overkings_dto_interactions_InteractionType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_interactions_InteractionsRestrictionGroup(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_ContainerType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_CraftToolType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_ItemBindingTime(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_ItemBindingType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_ItemPotionType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_ItemRarity(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_ItemTier(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_Profession(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_ProfileGiftSenderVisibility(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_ProfileGiftType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_items_SharpenerType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_mail_MailMessageFlag(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_mail_MailMessageSourceType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_platinum_PremiumAccountDuration(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_pvp_AttackPopupKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_quests_QuestAction(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_quests_QuestStatus(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_quests_RewardQuality(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_quests_objectives_QuestRarity(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_quests_objectives_SkirmishObjectiveType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_ratings_RatingSortField(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_ratings_RatingType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_ratings_StandingType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_relations_CharRelationType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_relations_ClanRelationType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_services_GiftServiceKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_services_NPCStatus(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_services_ResourcePointKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_services_ServiceExhaustion(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_services_ServiceType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_shop_ShopCurrency(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_shop_ShopKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_site_AccountSecurityResult(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_site_SiteAuthResultStatus(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_social_Sex(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_AbilityBonusActivator(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_AbilityBonusCatalyst(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_BonusItemKind(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_DamageType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_ProcExecutionType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_ProcStat(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_StatClass(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_StatFirstName(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_StatOperator(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_StatSubName(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_StatTag(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_stats_StatType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_system_EnterServiceResult(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_text_TemplateTextValueType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_tournament_League(self, o, b):
        b.writeByte(o.get('id'))

    def write_ru_bdirect_overkings_dto_tournament_TournamentStanding(self, o, b):
        b.writeByte(o.get('id'))

    def write_ru_bdirect_overkings_dto_tournament_TournamentTeamType(self, o, b):
        b.writeByte(o.get('id'))

    def write_ru_bdirect_overkings_dto_trade_TradeCancelType(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_trade_TradeCommitResult(self, o, b):
        b.writeInt(o.get('id'))

    def write_ru_bdirect_overkings_dto_trade_TradePrepareResult(self, o, b):
        b.writeInt(o.get('id'))
