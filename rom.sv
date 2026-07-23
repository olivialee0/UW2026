module rom (
    input  logic       clk,
    input  logic       rst,
    output logic [7:0] data_out
);

    // ROM containing 16 samples
    logic [7:0] rom [0:15];

    logic [3:0] addr;

    // Load hex file
    initial begin
        $readmemh("data.hex", rom);
    end

    always_ff @(posedge clk) begin
        if (rst) begin
            addr <= 0;
        end
        else begin
            addr <= addr + 1;
        end

        data_out <= rom[addr];
    end

endmodule