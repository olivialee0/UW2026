// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vsvbits_to_curr.h for the primary calling header

#include "Vsvbits_to_curr__pch.h"

void Vsvbits_to_curr___024root___timing_ready(Vsvbits_to_curr___024root* vlSelf);

VL_ATTR_COLD void Vsvbits_to_curr___024root___eval_static(Vsvbits_to_curr___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vsvbits_to_curr___024root___eval_static\n"); );
    Vsvbits_to_curr__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    {
        // Inlined CFunc: _eval_static__TOP
        vlSelfRef.bits_to_curr_tb__DOT__clk = 0U;
    }
    vlSelfRef.__VactTriggered[0U] = (0x0000000000000010ULL 
                                     | vlSelfRef.__VactTriggered[0U]);
    vlSelfRef.__VactTriggered[0U] = (0x0000000000000020ULL 
                                     | vlSelfRef.__VactTriggered[0U]);
    vlSelfRef.__Vtrigprevexpr___TOP__bits_to_curr_tb__DOT__clk__0 = 0U;
    vlSelfRef.__Vtrigprevexpr___TOP__bits_to_curr_tb__DOT__dut__DOT__ready__0 
        = vlSelfRef.bits_to_curr_tb__DOT__dut__DOT__ready;
    vlSelfRef.__Vtrigprevexpr_h8f949184__1 = (1U & 
                                              (~ (IData)(vlSelfRef.bits_to_curr_tb__DOT__dut__DOT__ready)));
    Vsvbits_to_curr___024root___timing_ready(vlSelf);
    do {
        vlSelfRef.__VactTriggeredAcc[vlSelfRef.__Vi] 
            = vlSelfRef.__VactTriggered[vlSelfRef.__Vi];
        vlSelfRef.__Vi = ((IData)(1U) + vlSelfRef.__Vi);
    } while ((0U >= vlSelfRef.__Vi));
}

VL_ATTR_COLD void Vsvbits_to_curr___024root___eval_final(Vsvbits_to_curr___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vsvbits_to_curr___024root___eval_final\n"); );
    Vsvbits_to_curr__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
}

VL_ATTR_COLD void Vsvbits_to_curr___024root___eval_settle(Vsvbits_to_curr___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vsvbits_to_curr___024root___eval_settle\n"); );
    Vsvbits_to_curr__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
}

bool Vsvbits_to_curr___024root___trigger_anySet__act(const VlUnpacked<QData/*63:0*/, 1> &in);

#ifdef VL_DEBUG
VL_ATTR_COLD void Vsvbits_to_curr___024root___dump_triggers__act(const VlUnpacked<QData/*63:0*/, 1> &triggers, const std::string &tag) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vsvbits_to_curr___024root___dump_triggers__act\n"); );
    // Body
    if ((1U & (~ (IData)(Vsvbits_to_curr___024root___trigger_anySet__act(triggers))))) {
        VL_DBG_MSGS("         No '" + tag + "' region triggers active\n");
    }
    if ((1U & (IData)(triggers[0U]))) {
        VL_DBG_MSGS("         '" + tag + "' region trigger index 0 is active: @(posedge bits_to_curr_tb.clk)\n");
    }
    if ((1U & (IData)((triggers[0U] >> 1U)))) {
        VL_DBG_MSGS("         '" + tag + "' region trigger index 1 is active: @(edge bits_to_curr_tb.clk)\n");
    }
    if ((1U & (IData)((triggers[0U] >> 2U)))) {
        VL_DBG_MSGS("         '" + tag + "' region trigger index 2 is active: @([true] __VdlySched.awaitingCurrentTime())\n");
    }
    if ((1U & (IData)((triggers[0U] >> 3U)))) {
        VL_DBG_MSGS("         '" + tag + "' region trigger index 3 is active: @(negedge bits_to_curr_tb.clk)\n");
    }
    if ((1U & (IData)((triggers[0U] >> 4U)))) {
        VL_DBG_MSGS("         '" + tag + "' region trigger index 4 is active: @( bits_to_curr_tb.dut.ready)\n");
    }
    if ((1U & (IData)((triggers[0U] >> 5U)))) {
        VL_DBG_MSGS("         '" + tag + "' region trigger index 5 is active: @( (~ bits_to_curr_tb.dut.ready))\n");
    }
}
#endif  // VL_DEBUG

VL_ATTR_COLD void Vsvbits_to_curr___024root___ctor_var_reset(Vsvbits_to_curr___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vsvbits_to_curr___024root___ctor_var_reset\n"); );
    Vsvbits_to_curr__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    const uint64_t __VscopeHash = VL_MURMUR64_HASH(vlSelf->vlNamep);
    vlSelf->bits_to_curr_tb__DOT__rst = VL_SCOPED_RAND_RESET_I(1, __VscopeHash, 2156528712015492833ull);
    vlSelf->bits_to_curr_tb__DOT__data_in = VL_SCOPED_RAND_RESET_I(4, __VscopeHash, 17635756248206738424ull);
    vlSelf->bits_to_curr_tb__DOT__fd = 0;
    vlSelf->bits_to_curr_tb__DOT__dut__DOT__ready = VL_SCOPED_RAND_RESET_I(1, __VscopeHash, 8306536032881206466ull);
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem0000[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 11206071594222043190ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem0001[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 1948726504310048066ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem0010[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 5358710171884997530ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem0011[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 6821508091652632022ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem0100[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 1626015369376579975ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem0101[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 10824850001474247139ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem0110[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 14000532649923949692ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem0111[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 636238546454946984ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem1000[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 6469396823419800190ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem1001[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 9465152997242583142ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem1010[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 14061555734923580421ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem1011[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 11223567229476804295ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem1100[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 4308205007942388456ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem1101[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 12439962409968261527ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem1110[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 1784845322675063954ull);
    }
    for (int __Vi0 = 0; __Vi0 < 1000; ++__Vi0) {
        vlSelf->bits_to_curr_tb__DOT__dut__DOT__mem1111[__Vi0] = VL_SCOPED_RAND_RESET_Q(64, __VscopeHash, 15726140129293474217ull);
    }
    vlSelf->__VdlySet__bits_to_curr_tb__DOT__data_in__v0 = 0;
    vlSelf->__VdlySet__bits_to_curr_tb__DOT__data_in__v1 = 0;
    vlSelf->__VdlySet__bits_to_curr_tb__DOT__data_in__v2 = 0;
    vlSelf->__VdlySet__bits_to_curr_tb__DOT__data_in__v3 = 0;
    vlSelf->__VdlySet__bits_to_curr_tb__DOT__data_in__v4 = 0;
    for (int __Vi0 = 0; __Vi0 < 1; ++__Vi0) {
        vlSelf->__VactTriggered[__Vi0] = 0;
    }
    for (int __Vi0 = 0; __Vi0 < 1; ++__Vi0) {
        vlSelf->__VactTriggeredAcc[__Vi0] = 0;
    }
    vlSelf->__Vtrigprevexpr___TOP__bits_to_curr_tb__DOT__clk__0 = 0;
    vlSelf->__Vtrigprevexpr___TOP__bits_to_curr_tb__DOT__dut__DOT__ready__0 = 0;
    vlSelf->__Vtrigprevexpr_h8f949184__1 = 0;
    for (int __Vi0 = 0; __Vi0 < 1; ++__Vi0) {
        vlSelf->__VnbaTriggered[__Vi0] = 0;
    }
    vlSelf->__Vi = 0;
}
