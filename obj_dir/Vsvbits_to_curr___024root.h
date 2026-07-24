// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vsvbits_to_curr.h for the primary calling header

#ifndef VERILATED_VSVBITS_TO_CURR___024ROOT_H_
#define VERILATED_VSVBITS_TO_CURR___024ROOT_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"


class Vsvbits_to_curr__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vsvbits_to_curr___024root final {
  public:

    // DESIGN SPECIFIC STATE
    CData/*0:0*/ bits_to_curr_tb__DOT__clk;
    CData/*0:0*/ bits_to_curr_tb__DOT__rst;
    CData/*3:0*/ bits_to_curr_tb__DOT__data_in;
    CData/*0:0*/ bits_to_curr_tb__DOT__dut__DOT__ready;
    CData/*0:0*/ __VdlySet__bits_to_curr_tb__DOT__data_in__v0;
    CData/*0:0*/ __VdlySet__bits_to_curr_tb__DOT__data_in__v1;
    CData/*0:0*/ __VdlySet__bits_to_curr_tb__DOT__data_in__v2;
    CData/*0:0*/ __VdlySet__bits_to_curr_tb__DOT__data_in__v3;
    CData/*0:0*/ __VdlySet__bits_to_curr_tb__DOT__data_in__v4;
    CData/*0:0*/ __Vtrigprevexpr___TOP__bits_to_curr_tb__DOT__clk__0;
    CData/*0:0*/ __Vtrigprevexpr___TOP__bits_to_curr_tb__DOT__dut__DOT__ready__0;
    CData/*0:0*/ __Vtrigprevexpr_h8f949184__1;
    CData/*0:0*/ __VactPhaseResult;
    CData/*0:0*/ __VinactPhaseResult;
    CData/*0:0*/ __VnbaPhaseResult;
    IData/*31:0*/ bits_to_curr_tb__DOT__fd;
    IData/*31:0*/ __VactIterCount;
    IData/*31:0*/ __VinactIterCount;
    IData/*31:0*/ __Vi;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem0000;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem0001;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem0010;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem0011;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem0100;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem0101;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem0110;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem0111;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem1000;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem1001;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem1010;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem1011;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem1100;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem1101;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem1110;
    VlUnpacked<QData/*63:0*/, 1000> bits_to_curr_tb__DOT__dut__DOT__mem1111;
    VlUnpacked<QData/*63:0*/, 1> __VactTriggered;
    VlUnpacked<QData/*63:0*/, 1> __VactTriggeredAcc;
    VlUnpacked<QData/*63:0*/, 1> __VnbaTriggered;
    VlDelayScheduler __VdlySched;
    VlTriggerScheduler __VtrigSched_hdfef649a__0;
    VlTriggerScheduler __VtrigSched_hdfef655b__0;
    VlTriggerScheduler __VtrigSched_h17a2d9a9__0;
    VlTriggerScheduler __VtrigSched_hc8f5cb88__0;

    // INTERNAL VARIABLES
    Vsvbits_to_curr__Syms* vlSymsp;
    const char* vlNamep;

    // CONSTRUCTORS
    Vsvbits_to_curr___024root(Vsvbits_to_curr__Syms* symsp, const char* namep);
    ~Vsvbits_to_curr___024root();
    VL_UNCOPYABLE(Vsvbits_to_curr___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
