// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table implementation internals

#include "Vsvbits_to_curr__pch.h"

Vsvbits_to_curr__Syms::Vsvbits_to_curr__Syms(VerilatedContext* contextp, const char* namep, Vsvbits_to_curr* modelp)
    : VerilatedSyms{contextp}
    // Setup internal state of the Syms class
    , __Vm_modelp{modelp}
    // Setup top module instance
    , TOP{this, namep}
{
    // Check resources
    Verilated::stackCheck(16305);
    // Setup sub module instances
    // Configure time unit / time precision
    _vm_contextp__->timeunit(-9);
    _vm_contextp__->timeprecision(-9);
    // Setup each module's pointers to their submodules
    // Setup each module's pointer back to symbol table (for public functions)
    TOP.__Vconfigure(true);
    // Setup scopes
}

Vsvbits_to_curr__Syms::~Vsvbits_to_curr__Syms() {
    // Tear down scopes
    // Tear down sub module instances
}
