"use client";

import * as d3 from "d3";
import { useEffect, useRef } from "react";
import { HeatmapBin } from "../lib/api";

type Props = {
  data: HeatmapBin[];
};

export default function HeatmapChart({ data }: Props) {
  const svgRef = useRef<SVGSVGElement | null>(null);

  useEffect(() => {
    if (!svgRef.current) return;
    const svg = d3.select(svgRef.current);
    svg.selectAll("*").remove();

    const width = 900;
    const height = 140;
    const margin = { top: 20, right: 20, bottom: 30, left: 20 };
    const innerWidth = width - margin.left - margin.right;
    const innerHeight = height - margin.top - margin.bottom;

    const g = svg
      .attr("viewBox", `0 0 ${width} ${height}`)
      .append("g")
      .attr("transform", `translate(${margin.left},${margin.top})`);

    const minX = d3.min(data, (d) => d.start_x) ?? 0;
    const maxX = d3.max(data, (d) => d.end_x) ?? 100;
    const x = d3.scaleLinear().domain([minX, maxX]).range([0, innerWidth]);

    const maxCount = d3.max(data, (d) => d.count) ?? 1;
    const color = d3
      .scaleSequential(d3.interpolateTurbo)
      .domain([0, maxCount]);

    g.selectAll("rect")
      .data(data)
      .enter()
      .append("rect")
      .attr("x", (d) => x(d.start_x))
      .attr("y", 0)
      .attr("width", (d) => Math.max(1, x(d.end_x) - x(d.start_x)))
      .attr("height", innerHeight)
      .attr("fill", (d) => color(d.count))
      .append("title")
      .text((d) => `${d.bin}: ${d.count} eliminations`);

    const axis = d3.axisBottom(x).ticks(10);
    g.append("g")
      .attr("transform", `translate(0,${innerHeight})`)
      .call(axis)
      .selectAll("text")
      .attr("font-size", "9px")
      .attr("transform", "rotate(35)")
      .style("text-anchor", "start");
  }, [data]);

  return <svg ref={svgRef} style={{ width: "100%", height: "160px" }} />;
}
