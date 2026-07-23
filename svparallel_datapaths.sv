module parallel_datapaths (
    input logic clk, rst_n,
    input logic [31:0] data_in,
    output logic [15:0] lane_A_out,
    output logic [15:0] lane_B_out
);
    // Lane A: Parallel pipeline register
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) lane_A_out <= '0;
        else lane_A_out <= data_in[31:16] + 16'd10; // Parallel op 1
    end

    // Lane B: Parallel pipeline register
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) lane_B_out <= '0;
        else lane_B_out <= data_in[15:0] - 16'd5;  // Parallel op 2
    end
endmodule
